//! Native primitive and generated fast-path codecs for Telegram's Type Language (TL).
//!
//! Primitive `tl_*` exports share the Python fallback's calling conventions. Optional `tl_fast_encode`, `tl_fast_decode` and `tl_fast_decode_record` exports return `None` when the constructor has no matching fast path. Malformed wire data raises `ValueError`, checked allocation failures raise `MemoryError`, and PyO3 conversion errors propagate unchanged. Large primitive-vector operations detach from Python.
//! `generated_tl.rs` supplies trusted metadata. Some descriptor indices and bit positions rely on generator invariants instead of per-call validation.

use std::borrow::Cow;

use pyo3::IntoPyObjectExt;
use pyo3::buffer::PyUntypedBuffer;
use pyo3::exceptions::{PyMemoryError, PyValueError};
use pyo3::prelude::*;
use pyo3::types::{PyByteArray, PyBytes, PyInt, PyMemoryView, PyModule, PySlice, PyTuple};
use pyo3::{intern, wrap_pyfunction};

use crate::crypto::{GIL_RELEASE_THRESHOLD_BYTES, detach_if_large};
use crate::generated_tl::fast_constructor;

/// Constructor identifier serialized before every generic TL `Vector`.
const TL_VECTOR_CONSTRUCTOR_ID: u32 = 0x1CB5C415;
/// Largest byte-string payload representable by TL's three-byte long length prefix.
const MAX_TL_BYTES_LENGTH: usize = 0xFF_FFFF;
/// MTProto limits for a single service message
const MAX_CONTAINER_MESSAGES: usize = 1024;
/// Maximum number of message identifiers or status bytes in one MTProto service vector
const MAX_SERVICE_MESSAGE_IDS: usize = 8192;
/// Constructor ID for MTProto acknowledgement vectors
const MSGS_ACK_ID: u32 = 0x62d6_b459;
/// Constructor ID for MTProto message status queries
const MSGS_STATE_REQ_ID: u32 = 0xda69_fb52;
/// Constructor ID for status replies correlated with a request
const MSGS_STATE_INFO_ID: u32 = 0x04de_b57d;
/// Constructor ID for MTProto retransmission requests
const MSG_RESEND_REQ_ID: u32 = 0x7d86_1a08;

/// Wire representation supported by the generated fast-constructor codec.
#[derive(Clone, Copy)]
pub(crate) enum FastWireType {
    /// Signed 32-bit little-endian integer.
    Int,
    /// Signed 64-bit little-endian integer.
    Long,
    /// Unsigned 64-bit little-endian integer.
    UInt64,
    /// TL length-prefixed bytes.
    Bytes,
    /// UTF-8 TL length-prefixed bytes.
    String,
    /// A generic TL vector of signed 64-bit integers.
    VectorLong,
    /// A generated object field supported only while encoding.
    Object,
    /// A constructor id represented by an otherwise fieldless object.
    EmptyObject,
    /// The complete remaining wire suffix.
    Raw,
    /// MTProto's message-container sequence.
    MessageContainer,
}

/// One generated field action used to encode or decode a fast TL constructor.
#[derive(Clone, Copy)]
pub(crate) enum FastFieldSpec {
    /// Reads or writes one flags word in the specified flags group.
    Flags {
        /// Zero-based generated flags-group index.
        group: usize,
    },
    /// Maps a generated boolean value to one bit in a flags word.
    True {
        /// Index of the Python tuple value that supplies or receives this boolean.
        value: usize,
        /// Zero-based generated flags-group index.
        group: usize,
        /// Bit position within `group`.
        bit: u32,
    },
    /// Maps a Python tuple value to a non-flag wire representation.
    Value {
        /// Index of the Python tuple value to encode or populate.
        value: usize,
        /// Wire representation of that tuple value.
        wire_type: FastWireType,
    },
}

/// Generated metadata for one selected TL constructor fast path.
pub(crate) struct FastConstructorSpec {
    /// Constructor id serialized for boxed values.
    pub(crate) constructor_id: u32,
    /// Generated schema name used in validation errors.
    pub(crate) name: &'static str,
    /// Whether this constructor has a native encoder.
    pub(crate) encode: bool,
    /// Whether this constructor has a native decoder.
    pub(crate) decode: bool,
    /// Exact number of Python tuple values expected by the fast path.
    pub(crate) value_count: usize,
    /// Ordered generated field descriptors.
    pub(crate) fields: &'static [FastFieldSpec],
}

/// Registers the fallback-compatible `tl_*` Python functions on `miniproto._native`.
///
/// Returns a PyO3 error if any function cannot be exported.
///
/// # Arguments
///
/// - `m`: The Python extension module receiving the TL callables.
pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(tl_encode_int, m)?)?;
    m.add_function(wrap_pyfunction!(tl_decode_int, m)?)?;
    m.add_function(wrap_pyfunction!(tl_encode_uint, m)?)?;
    m.add_function(wrap_pyfunction!(tl_decode_uint, m)?)?;
    m.add_function(wrap_pyfunction!(tl_encode_long, m)?)?;
    m.add_function(wrap_pyfunction!(tl_decode_long, m)?)?;
    m.add_function(wrap_pyfunction!(tl_encode_int128, m)?)?;
    m.add_function(wrap_pyfunction!(tl_decode_int128, m)?)?;
    m.add_function(wrap_pyfunction!(tl_encode_int256, m)?)?;
    m.add_function(wrap_pyfunction!(tl_decode_int256, m)?)?;
    m.add_function(wrap_pyfunction!(tl_encode_double, m)?)?;
    m.add_function(wrap_pyfunction!(tl_decode_double, m)?)?;
    m.add_function(wrap_pyfunction!(tl_encode_bytes, m)?)?;
    m.add_function(wrap_pyfunction!(tl_decode_bytes, m)?)?;
    m.add_function(wrap_pyfunction!(tl_encode_string, m)?)?;
    m.add_function(wrap_pyfunction!(tl_decode_string, m)?)?;
    m.add_function(wrap_pyfunction!(tl_encode_int_vector, m)?)?;
    m.add_function(wrap_pyfunction!(tl_decode_int_vector, m)?)?;
    m.add_function(wrap_pyfunction!(tl_encode_long_vector, m)?)?;
    m.add_function(wrap_pyfunction!(tl_decode_long_vector, m)?)?;
    m.add_function(wrap_pyfunction!(tl_fast_encode, m)?)?;
    m.add_function(wrap_pyfunction!(tl_fast_decode, m)?)?;
    m.add_function(wrap_pyfunction!(tl_fast_decode_record, m)?)?;
    Ok(())
}

/// Attempts Python `tl_fast_encode` for a generated constructor.
///
/// `values` must have the generated constructor's exact tuple arity; `boxed` controls whether the
/// constructor id is emitted. Returns `None` if no native encoder exists, encoded bytes on
/// success or a Python exception for incompatible values or generated metadata. PyO3 conversion
/// failures from tuple lookup/extraction propagate as `TypeError`, `OverflowError` or the source
/// Python exception; algorithm and descriptor validation failures intentionally use `ValueError`.
///
/// # Arguments
///
/// - `constructor_id`: Generated TL constructor id selecting a trusted fast-path descriptor.
/// - `values`: Python tuple whose exact arity and value types must match that descriptor.
/// - `boxed`: Whether to serialize the constructor id before its fields.
#[pyfunction]
#[pyo3(signature = (constructor_id, values, boxed=true))]
fn tl_fast_encode<'py>(
    constructor_id: u32,
    values: &Bound<'py, PyTuple>,
    boxed: bool,
) -> PyResult<Option<Bound<'py, PyBytes>>> {
    let Some(spec) = fast_constructor(constructor_id).filter(|spec| spec.encode) else {
        return Ok(None);
    };
    if values.len() != spec.value_count {
        return Err(PyValueError::new_err(format!(
            "{} fast encoder expected {} values, got {}",
            spec.name,
            spec.value_count,
            values.len()
        )));
    }
    let mut flags = [0_u32; 4];
    for field in spec.fields {
        if let FastFieldSpec::True { value, group, bit } = *field {
            if group >= flags.len() || bit >= 32 {
                return Err(PyValueError::new_err(
                    "generated TL flag descriptor is invalid",
                ));
            }
            if values.get_borrowed_item(value)?.extract::<bool>()? {
                flags[group] |= 1_u32 << bit;
            }
        }
    }
    let mut output = Vec::with_capacity(64);
    if boxed {
        output.extend_from_slice(&spec.constructor_id.to_le_bytes());
    }
    for (index, field) in spec.fields.iter().enumerate() {
        match *field {
            FastFieldSpec::Flags { group } => {
                let value = *flags
                    .get(group)
                    .ok_or_else(|| PyValueError::new_err("generated TL flag group is invalid"))?;
                output.extend_from_slice(&value.to_le_bytes());
            }
            FastFieldSpec::True { .. } => {}
            FastFieldSpec::Value { value, wire_type } => {
                let item = values.get_borrowed_item(value)?;
                if matches!(wire_type, FastWireType::MessageContainer)
                    && index + 1 == spec.fields.len()
                {
                    return finish_message_container(&output, &item).map(Some);
                }
                // Large upload parts and RPC results can go straight into the final Python bytes
                if index + 1 == spec.fields.len()
                    && constructor_id != MSGS_STATE_INFO_ID
                    && matches!(wire_type, FastWireType::Bytes | FastWireType::Raw)
                {
                    return finish_wire_bytes(
                        &output,
                        &item,
                        matches!(wire_type, FastWireType::Bytes),
                    )
                    .map(Some);
                }
                encode_fast_value(&mut output, &item, wire_type, constructor_id)?;
            }
        }
    }
    Ok(Some(PyBytes::new(values.py(), &output)))
}

/// Attempts Python `tl_fast_decode` for a generated constructor at `offset`.
///
/// `boxed` requires and verifies the constructor id. Returns `None` if no native decoder exists,
/// otherwise `(values_tuple, next_offset)`; malformed wire input raises a Python exception. This
/// conversion necessarily holds the GIL to create Python objects. PyO3 conversion errors are
/// propagated unchanged, whereas malformed TL bytes use `ValueError`. Descriptor indices and flag
/// bits come from trusted generated metadata and are not revalidated on every hot-path call.
///
/// # Arguments
///
/// - `py`: The acquired GIL token used to construct decoded Python values.
/// - `constructor_id`: Generated TL constructor id selecting a trusted fast-path descriptor.
/// - `data`: TL wire bytes to decode.
/// - `offset`: Byte offset at which this constructor begins.
/// - `boxed`: Whether `data` starts with and must match the constructor id.
#[pyfunction]
#[pyo3(signature = (constructor_id, data, offset=0, boxed=true))]
fn tl_fast_decode(
    py: Python<'_>,
    constructor_id: u32,
    data: &[u8],
    offset: i128,
    boxed: bool,
) -> PyResult<Option<(Py<PyTuple>, usize)>> {
    let offset = normalize_offset(offset)?;
    let Some(spec) = fast_constructor(constructor_id).filter(|spec| spec.decode) else {
        return Ok(None);
    };
    let mut values: Vec<Option<Py<PyAny>>> = (0..spec.value_count).map(|_| None).collect();
    let cursor = decode_fast_fields(py, spec, data, offset, boxed, |index, field| {
        values[index] = Some(field);
        Ok(())
    })?;
    if let Some(index) = values.iter().position(Option::is_none) {
        return Err(PyValueError::new_err(format!(
            "generated TL value {index} was not decoded"
        )));
    }
    Ok(Some((PyTuple::new(py, values)?.unbind(), cursor)))
}

/// Decode a generated record into a fresh object using its prebound frozen slot setters.
///
/// Schema-level token conversion stays with the tuple decoder. This entry point accepts only
/// records whose fields can be assigned directly, without Python-side transformations.
///
/// # Arguments
///
/// - `constructor_id`: Reviewed wire identifier of the exact generated class.
/// - `data`: Immutable TL wire bytes.
/// - `slots`: Generated owner class and tuple of slot setters in wire order.
/// - `new`: Python's `object.__new__` for a fresh data instance.
/// - `offset`: Byte index of the first constructor or field.
/// - `boxed`: Whether the input contains a constructor identifier.
/// - `complete`: Reject trailing bytes and return only the instance instead of an instance/offset pair.
#[pyfunction]
#[pyo3(signature = (constructor_id, data, slots, new, offset=0, boxed=true, complete=true))]
fn tl_fast_decode_record<'py>(
    constructor_id: u32,
    data: &[u8],
    slots: &Bound<'py, PyTuple>,
    new: &Bound<'py, PyAny>,
    offset: i128,
    boxed: bool,
    complete: bool,
) -> PyResult<Option<Bound<'py, PyAny>>> {
    let Some(spec) = fast_constructor(constructor_id).filter(|spec| spec.decode) else {
        return Ok(None);
    };
    let owner = slots.get_borrowed_item(0)?;
    let fields = slots.get_borrowed_item(1)?;
    let setters = fields.cast::<PyTuple>()?;
    if setters.len() != spec.value_count
        || spec.fields.iter().any(|field| {
            matches!(
                field,
                FastFieldSpec::Value {
                    wire_type: FastWireType::EmptyObject,
                    ..
                }
            )
        })
    {
        return Ok(None);
    }
    let py = slots.py();
    let start = normalize_offset(offset)?;
    let obj = new.call1((owner,))?;
    let cursor = decode_fast_fields(py, spec, data, start, boxed, |index, value| {
        setters.get_borrowed_item(index)?.call1((&obj, value))?;
        Ok(())
    })?;
    if !complete {
        return Ok(Some((obj, cursor).into_pyobject(py)?.into_any()));
    }
    if cursor != data.len() {
        return Err(PyValueError::new_err(
            "TL object payload has trailing bytes",
        ));
    }
    Ok(Some(obj))
}

/// Read one wire value and deliver each field to a tuple builder or a generated slot setter.
///
/// # Arguments
///
/// - `py`: Attached interpreter token for decoded Python values.
/// - `spec`: Trusted generated specification of the enclosing constructor.
/// - `data`: Immutable TL wire data.
/// - `offset`: Byte index of the first constructor or field.
/// - `boxed`: Whether to check for a matching constructor first.
/// - `store`: Stores a decoded Python field at a zero-based value index.
fn decode_fast_fields(
    py: Python<'_>,
    spec: &FastConstructorSpec,
    data: &[u8],
    offset: usize,
    boxed: bool,
    mut store: impl FnMut(usize, Py<PyAny>) -> PyResult<()>,
) -> PyResult<usize> {
    if offset > data.len() {
        return Err(PyValueError::new_err(
            "TL data ended before the requested value could be decoded",
        ));
    }
    let mut cursor = offset;
    if boxed {
        let actual = u32::from_le_bytes(read_fixed::<4>(data, cursor)?);
        cursor = cursor
            .checked_add(4)
            .ok_or_else(|| PyValueError::new_err("TL offset overflow"))?;
        if actual != spec.constructor_id {
            return Err(PyValueError::new_err(format!(
                "expected constructor 0x{:08x}, got 0x{actual:08x}",
                spec.constructor_id
            )));
        }
    }
    let mut flags = [0_u32; 4];
    for field in spec.fields {
        match *field {
            FastFieldSpec::Flags { group } => {
                if group >= flags.len() {
                    return Err(PyValueError::new_err("generated TL flag group is invalid"));
                }
                flags[group] = u32::from_le_bytes(read_fixed::<4>(data, cursor)?);
                cursor += 4;
            }
            FastFieldSpec::True { value, group, bit } => {
                let group_flags = *flags
                    .get(group)
                    .ok_or_else(|| PyValueError::new_err("generated TL flag group is invalid"))?;
                store(value, (group_flags & (1_u32 << bit) != 0).into_py_any(py)?)?;
            }
            FastFieldSpec::Value { value, wire_type } => {
                let decoded =
                    decode_fast_value(py, data, &mut cursor, wire_type, spec.constructor_id)?;
                store(value, decoded)?;
            }
        }
    }
    Ok(cursor)
}

/// Check the service message limit without restricting ordinary API vectors
///
/// # Arguments
///
/// - `constructor_id`: Wire ID of the service message that owns the vector
/// - `count`: Number of message identifiers in the vector
fn validate_message_id_count(constructor_id: u32, count: usize) -> PyResult<()> {
    if count > MAX_SERVICE_MESSAGE_IDS
        && matches!(
            constructor_id,
            MSGS_ACK_ID | MSGS_STATE_REQ_ID | MSG_RESEND_REQ_ID
        )
    {
        return Err(PyValueError::new_err(
            "MTProto service vector cannot exceed 8192 message IDs",
        ));
    }
    Ok(())
}

/// Check one status byte per message, allowing the five documented high-bit modifiers
///
/// # Arguments
///
/// - `statuses`: Encoded status bytes in the order of the requested messages
fn validate_message_statuses(statuses: &[u8]) -> PyResult<()> {
    if statuses.len() > MAX_SERVICE_MESSAGE_IDS {
        return Err(PyValueError::new_err(
            "MTProto state info cannot exceed 8192 bytes",
        ));
    }
    if statuses.iter().any(|status| !matches!(status & 7, 1..=4)) {
        return Err(PyValueError::new_err(
            "MTProto message status byte is invalid",
        ));
    }
    Ok(())
}

/// Check the number of messages before allocating the container
///
/// # Arguments
///
/// - `count`: Declared number of messages in a simple container
fn validate_container_count(count: usize) -> PyResult<()> {
    if count > MAX_CONTAINER_MESSAGES {
        return Err(PyValueError::new_err(
            "MTProto container cannot exceed 1024 messages",
        ));
    }
    Ok(())
}

/// Check the nonnegative message sequence and a body of at least one whole TL word
///
/// # Arguments
///
/// - `seq_no`: Sequence number carried by the inner message
/// - `length`: Declared byte length of the inner message body
fn validate_container_member(seq_no: i32, length: i32) -> PyResult<()> {
    if seq_no < 0 {
        return Err(PyValueError::new_err(
            "MTProto sequence number cannot be negative",
        ));
    }
    if length < 4 || length % 4 != 0 {
        return Err(PyValueError::new_err(
            "MTProto container item length is invalid",
        ));
    }
    Ok(())
}

/// Appends one generated field value to a fast-path TL output buffer.
///
/// Returns a Python exception for incompatible Python values, unrepresentable sizes or an
/// encode-only generated object mismatch.
///
/// # Arguments
///
/// - `output`: Destination buffer receiving the encoded field.
/// - `value`: Python value to convert according to `wire_type`.
/// - `wire_type`: Trusted generated representation directive for `value`.
/// - `constructor_id`: Enclosing constructor for service-specific limits
fn encode_fast_value(
    output: &mut Vec<u8>,
    value: &Bound<'_, PyAny>,
    wire_type: FastWireType,
    constructor_id: u32,
) -> PyResult<()> {
    match wire_type {
        FastWireType::Int => output.extend_from_slice(&value.extract::<i32>()?.to_le_bytes()),
        FastWireType::Long => output.extend_from_slice(&value.extract::<i64>()?.to_le_bytes()),
        FastWireType::UInt64 => output.extend_from_slice(&value.extract::<u64>()?.to_le_bytes()),
        FastWireType::Bytes => {
            let bytes = wire_bytes(value)?;
            if constructor_id == MSGS_STATE_INFO_ID {
                validate_message_statuses(bytes.as_bytes())?;
            }
            append_tl_bytes(output, bytes.as_bytes())?;
        }
        FastWireType::String => append_tl_bytes(output, value.extract::<&str>()?.as_bytes())?,
        FastWireType::VectorLong => {
            validate_message_id_count(constructor_id, value.len()?)?;
            let values = extract_integers::<i64>(value)?;
            validate_message_id_count(constructor_id, values.len())?;
            append_i64_vector(output, &values)?;
        }
        FastWireType::Object | FastWireType::EmptyObject | FastWireType::Raw => {
            output.extend_from_slice(wire_bytes(value)?.as_bytes());
        }
        FastWireType::MessageContainer => {
            return Err(PyValueError::new_err(
                "generated TL message container must be the final field",
            ));
        }
    }
    Ok(())
}

/// Validate message headers, then copy immutable bodies directly to one Python container
///
/// # Arguments
///
/// - `prefix`: Already encoded fields, including the constructor for boxed containers.
/// - `value`: Sequence of message identifier, sequence number and body triples.
fn finish_message_container<'py>(
    prefix: &[u8],
    value: &Bound<'py, PyAny>,
) -> PyResult<Bound<'py, PyBytes>> {
    let py = value.py();
    let count = value.len()?;
    validate_container_count(count)?;
    let mut messages = Vec::with_capacity(count);
    let mut size = prefix.len() + 4;
    for item in value.try_iter()? {
        validate_container_count(messages.len() + 1)?;
        let (msg_id, seq_no, body) = item?.extract::<(i64, i32, Bound<'_, PyAny>)>()?;
        let body = if let Ok(bytes) = body.cast::<PyBytes>() {
            bytes.clone()
        } else {
            // Direct callers can supply other byte sequences, snapshot them before checking lengths
            PyBytes::new(py, &body.extract::<Vec<u8>>()?)
        };
        let length = body.as_bytes().len();
        let body_len = i32::try_from(length)
            .map_err(|_| PyValueError::new_err("MTProto container body exceeds int32"))?;
        validate_container_member(seq_no, body_len)?;
        size = size
            .checked_add(16 + length)
            .filter(|&size| size <= isize::MAX as usize)
            .ok_or_else(|| PyValueError::new_err("MTProto container size overflow"))?;
        messages.push((msg_id, seq_no, body_len, body));
    }
    PyBytes::new_with_writer(py, size, |writer| {
        writer.write_bytes(prefix)?;
        writer.write_bytes(&(messages.len() as i32).to_le_bytes())?;
        for (msg_id, seq_no, body_len, body) in messages {
            writer.write_bytes(&msg_id.to_le_bytes())?;
            writer.write_bytes(&seq_no.to_le_bytes())?;
            writer.write_bytes(&body_len.to_le_bytes())?;
            writer.write_bytes(body.as_bytes())?;
        }
        Ok(())
    })
}

/// Decodes one generated field from `data`, advancing `cursor` and creating a Python value.
///
/// Returns a Python exception for malformed data or unsupported generated decode types; requires
/// the GIL through `py` because the result is a Python object.
///
/// # Arguments
///
/// - `py`: The acquired GIL token used to create the decoded Python value.
/// - `data`: Complete TL input buffer.
/// - `cursor`: Mutable offset advanced past the decoded field.
/// - `wire_type`: Trusted generated representation directive for the field.
/// - `constructor_id`: Enclosing constructor for service-specific limits
fn decode_fast_value(
    py: Python<'_>,
    data: &[u8],
    cursor: &mut usize,
    wire_type: FastWireType,
    constructor_id: u32,
) -> PyResult<Py<PyAny>> {
    match wire_type {
        FastWireType::Int => {
            let value = i32::from_le_bytes(read_fixed::<4>(data, *cursor)?);
            *cursor += 4;
            value.into_py_any(py)
        }
        FastWireType::Long => {
            let value = i64::from_le_bytes(read_fixed::<8>(data, *cursor)?);
            *cursor += 8;
            value.into_py_any(py)
        }
        FastWireType::UInt64 => {
            let value = u64::from_le_bytes(read_fixed::<8>(data, *cursor)?);
            *cursor += 8;
            value.into_py_any(py)
        }
        FastWireType::Bytes => {
            let (value, next) = decode_tl_bytes_slice(data, *cursor)?;
            if constructor_id == MSGS_STATE_INFO_ID {
                validate_message_statuses(value)?;
            }
            *cursor = next;
            Ok(PyBytes::new(py, value).into_any().unbind())
        }
        FastWireType::String => {
            let (value, next) = decode_tl_bytes_slice(data, *cursor)?;
            *cursor = next;
            let value = std::str::from_utf8(value)
                .map_err(|_| PyValueError::new_err("TL string payload is not valid UTF-8"))?;
            value.into_py_any(py)
        }
        FastWireType::VectorLong => {
            let (count, start, next) = decode_vector_layout(data, *cursor, 8)?;
            validate_message_id_count(constructor_id, count)?;
            let value = data[start..next]
                .as_chunks::<8>()
                .0
                .iter()
                .map(|&word| i64::from_le_bytes(word));
            *cursor = next;
            Ok(PyTuple::new(py, value)?.into_any().unbind())
        }
        FastWireType::EmptyObject => {
            let constructor_id = u32::from_le_bytes(read_fixed::<4>(data, *cursor)?);
            *cursor += 4;
            constructor_id.into_py_any(py)
        }
        FastWireType::Raw => {
            read_slice(data, *cursor, 0)?;
            let value = PyBytes::new(py, &data[*cursor..]).into_any().unbind();
            *cursor = data.len();
            Ok(value)
        }
        FastWireType::MessageContainer => decode_message_container(py, data, cursor),
        FastWireType::Object => Err(PyValueError::new_err(
            "generated TL object fields are encode-only",
        )),
    }
}

/// Decodes an MTProto message-container field into a Python tuple of `(id, seq_no, body)` tuples.
///
/// Advances `cursor` and returns Python exceptions for truncated, negative, oversized, or
/// unallocatable container contents.
///
/// # Arguments
///
/// - `py`: The acquired GIL token used to create the result tuple and bytes objects.
/// - `data`: Complete TL input buffer containing the container.
/// - `cursor`: Mutable offset advanced past every decoded member.
fn decode_message_container(
    py: Python<'_>,
    data: &[u8],
    cursor: &mut usize,
) -> PyResult<Py<PyAny>> {
    let count = i32::from_le_bytes(read_fixed::<4>(data, *cursor)?);
    *cursor += 4;
    if count < 0 {
        return Err(PyValueError::new_err(
            "MTProto container count cannot be negative",
        ));
    }
    let count = usize::try_from(count)
        .map_err(|_| PyValueError::new_err("MTProto container count is invalid"))?;
    validate_container_count(count)?;
    let minimum = count
        .checked_mul(16)
        .ok_or_else(|| PyValueError::new_err("MTProto container size overflow"))?;
    read_slice(data, *cursor, minimum)?;
    let mut messages = Vec::new();
    messages
        .try_reserve_exact(count)
        .map_err(|_| PyMemoryError::new_err("failed to allocate MTProto container values"))?;
    for _ in 0..count {
        let msg_id = i64::from_le_bytes(read_fixed::<8>(data, *cursor)?);
        *cursor += 8;
        let seq_no = i32::from_le_bytes(read_fixed::<4>(data, *cursor)?);
        *cursor += 4;
        let body_len = i32::from_le_bytes(read_fixed::<4>(data, *cursor)?);
        *cursor += 4;
        validate_container_member(seq_no, body_len)?;
        let body = read_slice(data, *cursor, body_len as usize)?;
        *cursor += body.len();
        messages.push((msg_id, seq_no, PyBytes::new(py, body)).into_py_any(py)?);
    }
    Ok(PyTuple::new(py, messages)?.into_any().unbind())
}

/// Builds the header word, its wire size and the zero-padding length of a byte field
///
/// # Arguments
///
/// - `length`: Raw byte count before prefix and padding.
/// - `framed`: Whether this is a TL byte string or an unframed RPC suffix.
fn bytes_layout(length: usize, framed: bool) -> PyResult<([u8; 4], usize, usize)> {
    if !framed {
        return Ok(([0; 4], 0, 0));
    }
    if length > MAX_TL_BYTES_LENGTH {
        return Err(PyValueError::new_err(
            "TL bytes payload exceeds 24-bit length",
        ));
    }
    let (header, width) = if length <= 253 {
        ([length as u8, 0, 0, 0], 1)
    } else {
        (((length as u32) << 8 | 254).to_le_bytes(), 4)
    };
    Ok((
        header,
        width,
        (length + width).next_multiple_of(4) - length - width,
    ))
}

/// Writes an immutable field into the final Python bytes without an intermediate payload buffer
///
/// # Arguments
///
/// - `py`: Attached interpreter token used to allocate the result.
/// - `prefix`: Previously encoded fields.
/// - `value`: Immutable payload to append.
/// - `framed`: Whether to prefix and pad this field.
fn finish_bytes_slice<'py>(
    py: Python<'py>,
    prefix: &[u8],
    value: &[u8],
    framed: bool,
) -> PyResult<Bound<'py, PyBytes>> {
    let (header, width, padding) = bytes_layout(value.len(), framed)?;
    let size = prefix.len() + width + value.len() + padding;
    PyBytes::new_with_writer(py, size, |writer| {
        writer.write_bytes(prefix)?;
        writer.write_bytes(&header[..width])?;
        writer.write_bytes(value)?;
        if padding > 0 {
            writer.write_bytes(&[0; 3][..padding])?;
        }
        Ok(())
    })
}

/// Copies one Python buffer into the final output while keeping mutable exporters pinned
///
/// # Arguments
///
/// - `prefix`: Previously encoded fields.
/// - `value`: Python bytes, bytearray or memoryview in logical order.
/// - `framed`: Whether to prefix and pad this field.
fn finish_wire_bytes<'py>(
    prefix: &[u8],
    value: &Bound<'py, PyAny>,
    framed: bool,
) -> PyResult<Bound<'py, PyBytes>> {
    let py = value.py();
    if let Ok(bytes) = value.cast::<PyBytes>() {
        return finish_bytes_slice(py, prefix, bytes.as_bytes(), framed);
    }
    let view = PyMemoryView::from(value)?;
    let buffer = PyUntypedBuffer::get(&view)?;
    let length = buffer.len_bytes();
    // Empty strided views can pass the C contiguity check while rejecting a simple buffer export
    if length == 0 {
        return finish_bytes_slice(py, prefix, &[], framed);
    }
    let (header, width, padding) = bytes_layout(length, framed)?;
    if !buffer.is_c_contiguous() {
        let snapshot = view
            .call_method0(intern!(py, "tobytes"))?
            .cast_into::<PyBytes>()?;
        return finish_bytes_slice(py, prefix, snapshot.as_bytes(), framed);
    }
    // Let Python copy exported buffers into one immutable allocation without borrowing mutable memory in Rust
    let parts = (
        PyBytes::new(py, prefix),
        PyBytes::new(py, &header[..width]),
        view,
        PyBytes::new(py, &[0; 3][..padding]),
    );
    Ok(PyBytes::new(py, &[])
        .call_method1(intern!(py, "join"), (parts,))?
        .cast_into::<PyBytes>()?)
}

/// Appends a checked, length-prefixed TL field to a constructor under construction
///
/// # Arguments
///
/// - `output`: Destination buffer receiving the encoded TL bytes field.
/// - `value`: Raw bytes to prefix and pad.
fn append_tl_bytes(output: &mut Vec<u8>, value: &[u8]) -> PyResult<()> {
    let (header, width, padding) = bytes_layout(value.len(), true)?;
    output
        .try_reserve(width + value.len() + padding)
        .map_err(|_| PyMemoryError::new_err("failed to allocate TL fast-path output"))?;
    output.extend_from_slice(&header[..width]);
    output.extend_from_slice(value);
    output.resize(output.len() + padding, 0);
    Ok(())
}

/// Borrows immutable Python bytes or snapshots another buffer in logical byte order.
///
/// # Arguments
///
/// - `value`: Byte buffer supplied by a scalar or generated TL encoder.
fn wire_bytes<'py>(value: &Bound<'py, PyAny>) -> PyResult<Bound<'py, PyBytes>> {
    if let Ok(bytes) = value.cast::<PyBytes>() {
        return Ok(bytes.clone());
    }
    Ok(PyMemoryView::from(value)?
        .call_method0("tobytes")?
        .cast_into::<PyBytes>()?)
}

/// Borrows one padded TL bytes payload and returns it with its next aligned offset.
///
/// Returns `ValueError` for a malformed prefix, truncated payload, missing or nonzero padding, or offset overflow.
///
/// # Arguments
///
/// - `data`: Complete TL input buffer.
/// - `offset`: Byte offset at which the TL bytes length prefix starts.
fn decode_tl_bytes_slice(data: &[u8], offset: usize) -> PyResult<(&[u8], usize)> {
    let first = *data
        .get(offset)
        .ok_or_else(|| PyValueError::new_err("TL data ended before bytes length"))?;
    if first == 255 {
        return Err(PyValueError::new_err("invalid TL bytes length prefix"));
    }
    let (length, payload_offset) = if first == 254 {
        let length_bytes = read_slice(data, offset + 1, 3)?;
        let length =
            u32::from_le_bytes([length_bytes[0], length_bytes[1], length_bytes[2], 0]) as usize;
        if length < 254 {
            return Err(PyValueError::new_err("noncanonical TL bytes length prefix"));
        }
        (length, offset + 4)
    } else {
        (first as usize, offset + 1)
    };
    let payload = read_slice(data, payload_offset, length)?;
    let next_offset = payload_offset
        .checked_add(length)
        .and_then(|value| value.checked_add((4 - (value - offset) % 4) % 4))
        .ok_or_else(|| PyValueError::new_err("TL bytes payload offset overflow"))?;
    if next_offset > data.len() {
        return Err(PyValueError::new_err("TL data ended before bytes padding"));
    }
    if data[payload_offset + length..next_offset]
        .iter()
        .any(|byte| *byte != 0)
    {
        return Err(PyValueError::new_err("TL bytes padding must be zero"));
    }
    Ok((payload, next_offset))
}

/// Encodes Python `tl_encode_int(value)` as a four-byte little-endian signed integer.
///
/// # Arguments
///
/// - `value`: Signed 32-bit integer to serialize.
#[pyfunction]
fn tl_encode_int(value: i32) -> Vec<u8> {
    value.to_le_bytes().to_vec()
}

/// Decodes Python `tl_decode_int(data, offset)` and returns `(value, next_offset)` or `ValueError`.
///
/// # Arguments
///
/// - `data`: TL bytes containing a four-byte signed integer.
/// - `offset`: Byte offset at which the integer starts.
#[pyfunction]
fn tl_decode_int(data: &[u8], offset: i128) -> PyResult<(i32, usize)> {
    let offset = normalize_offset(offset)?;
    let bytes = read_fixed::<4>(data, offset)?;
    Ok((i32::from_le_bytes(bytes), offset + 4))
}

/// Encodes Python `tl_encode_uint(value)` as a four-byte little-endian unsigned integer.
///
/// # Arguments
///
/// - `value`: Unsigned 32-bit integer to serialize.
#[pyfunction]
fn tl_encode_uint(value: u32) -> Vec<u8> {
    value.to_le_bytes().to_vec()
}

/// Decodes Python `tl_decode_uint(data, offset)` and returns `(value, next_offset)` or `ValueError`.
///
/// # Arguments
///
/// - `data`: TL bytes containing a four-byte unsigned integer.
/// - `offset`: Byte offset at which the integer starts.
#[pyfunction]
fn tl_decode_uint(data: &[u8], offset: i128) -> PyResult<(u32, usize)> {
    let offset = normalize_offset(offset)?;
    let bytes = read_fixed::<4>(data, offset)?;
    Ok((u32::from_le_bytes(bytes), offset + 4))
}

/// Encodes Python `tl_encode_long(value)` as an eight-byte little-endian signed integer.
///
/// # Arguments
///
/// - `value`: Signed 64-bit integer to serialize.
#[pyfunction]
fn tl_encode_long(value: i64) -> Vec<u8> {
    value.to_le_bytes().to_vec()
}

/// Decodes Python `tl_decode_long(data, offset)` and returns `(value, next_offset)` or `ValueError`.
///
/// # Arguments
///
/// - `data`: TL bytes containing an eight-byte signed integer.
/// - `offset`: Byte offset at which the integer starts.
#[pyfunction]
fn tl_decode_long(data: &[u8], offset: i128) -> PyResult<(i64, usize)> {
    let offset = normalize_offset(offset)?;
    let bytes = read_fixed::<8>(data, offset)?;
    Ok((i64::from_le_bytes(bytes), offset + 8))
}

/// Encodes Python `tl_encode_int128(value)` to 16 little-endian bytes via `int.to_bytes`.
///
/// Python raises if `value` cannot fit the requested unsigned representation.
///
/// # Arguments
///
/// - `value`: Python integer to convert to exactly 16 little-endian bytes.
#[pyfunction]
fn tl_encode_int128(value: &Bound<'_, PyAny>) -> PyResult<Vec<u8>> {
    py_int_to_le_bytes(value, 16)
}

/// Decodes Python `tl_decode_int128(data, offset)` to a Python integer and next offset.
///
/// Returns `ValueError` for truncated input and holds the GIL to construct the Python integer.
///
/// # Arguments
///
/// - `py`: The acquired GIL token used to construct the Python integer.
/// - `data`: TL bytes containing a 16-byte integer field.
/// - `offset`: Byte offset at which the fixed-width field starts.
#[pyfunction]
fn tl_decode_int128(py: Python<'_>, data: &[u8], offset: i128) -> PyResult<(Py<PyAny>, usize)> {
    let offset = normalize_offset(offset)?;
    let value = u128::from_le_bytes(read_fixed::<16>(data, offset)?).into_py_any(py)?;
    Ok((value, offset + 16))
}

/// Encodes Python `tl_encode_int256(value)` to 32 little-endian bytes via `int.to_bytes`.
///
/// Python raises if `value` cannot fit the requested unsigned representation.
///
/// # Arguments
///
/// - `value`: Python integer to convert to exactly 32 little-endian bytes.
#[pyfunction]
fn tl_encode_int256(value: &Bound<'_, PyAny>) -> PyResult<Vec<u8>> {
    py_int_to_le_bytes(value, 32)
}

/// Decodes Python `tl_decode_int256(data, offset)` to a Python integer and next offset.
///
/// Returns `ValueError` for truncated input and holds the GIL to construct the Python integer.
///
/// # Arguments
///
/// - `py`: The acquired GIL token used to construct the Python integer.
/// - `data`: TL bytes containing a 32-byte integer field.
/// - `offset`: Byte offset at which the fixed-width field starts.
#[pyfunction]
fn tl_decode_int256(py: Python<'_>, data: &[u8], offset: i128) -> PyResult<(Py<PyAny>, usize)> {
    let offset = normalize_offset(offset)?;
    let value = py_int_from_le_bytes(py, read_slice(data, offset, 32)?)?;
    Ok((value, offset + 32))
}

/// Encodes Python `tl_encode_double(value)` as eight IEEE-754 little-endian bytes.
///
/// # Arguments
///
/// - `value`: Double-precision value to serialize.
#[pyfunction]
fn tl_encode_double(value: f64) -> Vec<u8> {
    value.to_le_bytes().to_vec()
}

/// Decodes Python `tl_decode_double(data, offset)` and returns `(value, next_offset)` or `ValueError`.
///
/// # Arguments
///
/// - `data`: TL bytes containing an eight-byte double.
/// - `offset`: Byte offset at which the double starts.
#[pyfunction]
fn tl_decode_double(data: &[u8], offset: i128) -> PyResult<(f64, usize)> {
    let offset = normalize_offset(offset)?;
    let bytes = read_fixed::<8>(data, offset)?;
    Ok((f64::from_le_bytes(bytes), offset + 8))
}

/// Encodes Python `tl_encode_bytes(value)` with TL's short/long length prefix and zero padding.
///
/// # Arguments
///
/// - `value`: Must contain at most `2**24 - 1` bytes.
#[pyfunction]
fn tl_encode_bytes<'py>(value: &Bound<'py, PyAny>) -> PyResult<Bound<'py, PyBytes>> {
    finish_wire_bytes(&[], value, true)
}

/// Decodes Python `tl_decode_bytes(data, offset)` and returns bytes plus the next aligned offset.
///
/// Returns `ValueError` for malformed or truncated TL data.
///
/// # Arguments
///
/// - `data`: TL bytes containing one length-prefixed byte field.
/// - `offset`: Byte offset at which the field starts.
#[pyfunction]
fn tl_decode_bytes(data: &[u8], offset: i128) -> PyResult<(&[u8], usize)> {
    let offset = normalize_offset(offset)?;
    decode_tl_bytes_slice(data, offset)
}

/// Encodes Python `tl_encode_string(value)` as UTF-8 TL bytes.
///
/// # Arguments
///
/// - `py`: Attached interpreter token used to allocate the result.
/// - `value`: Its UTF-8 encoding must contain at most `2**24 - 1` bytes.
#[pyfunction]
fn tl_encode_string<'py>(py: Python<'py>, value: &str) -> PyResult<Bound<'py, PyBytes>> {
    finish_bytes_slice(py, &[], value.as_bytes(), true)
}

/// Decodes Python `tl_decode_string(data, offset)` as UTF-8 and returns it with the next offset.
///
/// Returns `ValueError` for malformed TL data or non-UTF-8 payload bytes.
///
/// # Arguments
///
/// - `data`: TL bytes containing one length-prefixed string field.
/// - `offset`: Byte offset at which the field starts.
#[pyfunction]
fn tl_decode_string(data: &[u8], offset: i128) -> PyResult<(&str, usize)> {
    let offset = normalize_offset(offset)?;
    let (bytes, new_offset) = decode_tl_bytes_slice(data, offset)?;
    std::str::from_utf8(bytes)
        .map(|value| (value, new_offset))
        .map_err(|_| PyValueError::new_err("TL string payload is not valid UTF-8"))
}

/// Converts the public wrapper's immutable tuple without creating a Python iterator or owning each item
///
/// # Arguments
///
/// - `T`: Signed integer representation of one element.
/// - `values`: A materialized tuple or a sequence passed directly to the extension.
fn extract_integers<'py, T: FromPyObjectOwned<'py>>(
    values: &Bound<'py, PyAny>,
) -> PyResult<Vec<T>> {
    let Ok(items) = values.cast_exact::<PyTuple>() else {
        return values.extract();
    };
    checked_vector_capacity(items.len(), size_of::<T>())?;
    let mut result = Vec::new();
    result
        .try_reserve_exact(items.len())
        .map_err(|_| PyMemoryError::new_err("failed to allocate TL vector"))?;
    for item in items.iter_borrowed() {
        result.push(item.extract::<T>().map_err(Into::into)?);
    }
    Ok(result)
}

/// Serializes a tuple directly into Python output, detaching larger vectors after integer extraction
///
/// # Arguments
///
/// - `T`: Signed integer representation.
/// - `WIDTH`: Width of a single encoded integer in bytes.
/// - `py`: Attached interpreter token used to allocate and detach.
/// - `values`: A Python sequence of integer values.
/// - `to_bytes`: Conversion to the element's little-endian wire bytes.
#[inline]
fn encode_integer_vector<'py, T: FromPyObjectOwned<'py> + Send, const WIDTH: usize>(
    py: Python<'py>,
    values: &Bound<'py, PyAny>,
    to_bytes: fn(T) -> [u8; WIDTH],
) -> PyResult<Bound<'py, PyBytes>> {
    let write_header = |output: &mut [u8], count: usize| {
        output[..4].copy_from_slice(&TL_VECTOR_CONSTRUCTOR_ID.to_le_bytes());
        output[4..8].copy_from_slice(&(count as i32).to_le_bytes());
    };
    if let Ok(items) = values.cast_exact::<PyTuple>()
        && items.len() <= GIL_RELEASE_THRESHOLD_BYTES / WIDTH
    {
        let capacity = checked_vector_capacity(items.len(), WIDTH)?;
        return PyBytes::new_with(py, capacity, |output| {
            write_header(output, items.len());
            for (slot, item) in output[8..]
                .as_chunks_mut::<WIDTH>()
                .0
                .iter_mut()
                .zip(items.iter_borrowed())
            {
                *slot = to_bytes(item.extract::<T>().map_err(Into::into)?);
            }
            Ok(())
        });
    }
    let items = extract_integers::<T>(values)?;
    let capacity = checked_vector_capacity(items.len(), WIDTH)?;
    PyBytes::new_with(py, capacity, |output| {
        write_header(output, items.len());
        detach_if_large(py, capacity - 8, move || {
            for (slot, item) in output[8..].as_chunks_mut::<WIDTH>().0.iter_mut().zip(items) {
                *slot = to_bytes(item);
            }
        });
        Ok(())
    })
}

/// Encodes Python `tl_encode_int_vector(values)` as a generic TL vector of 32-bit integers.
///
/// Large vector encoding releases the GIL; invalid size or allocation raises a Python exception.
///
/// # Arguments
///
/// - `py`: The acquired GIL token used to detach large vector encoding.
/// - `values`: Signed 32-bit values to serialize.
#[pyfunction]
fn tl_encode_int_vector<'py>(
    py: Python<'py>,
    values: &Bound<'py, PyAny>,
) -> PyResult<Bound<'py, PyBytes>> {
    encode_integer_vector(py, values, i32::to_le_bytes)
}

/// Decodes Python `tl_decode_int_vector(data, offset)` into values and a next offset.
///
/// The signed Python offset must fit `usize`; large decoding releases the GIL and malformed input
/// returns a Python exception.
///
/// # Arguments
///
/// - `py`: The acquired GIL token used to detach large vector decoding.
/// - `data`: TL bytes containing a generic integer vector.
/// - `offset`: Python-facing signed byte offset that must convert to `usize`.
#[pyfunction]
fn tl_decode_int_vector(
    py: Python<'_>,
    data: &Bound<'_, PyAny>,
    offset: i128,
) -> PyResult<(Py<PyTuple>, usize)> {
    with_vector_payload(data, normalize_offset(offset)?, 4, |payload| {
        if payload.len() <= GIL_RELEASE_THRESHOLD_BYTES {
            let values = payload
                .as_chunks::<4>()
                .0
                .iter()
                .map(|&word| i32::from_le_bytes(word));
            return Ok(PyTuple::new(py, values)?.unbind());
        }
        let values = py.detach(move || decode_i32_vector_payload(payload))?;
        Ok(PyTuple::new(py, values)?.unbind())
    })
}

/// Encodes Python `tl_encode_long_vector(values)` as a generic TL vector of 64-bit integers.
///
/// Large vector encoding releases the GIL; invalid size or allocation raises a Python exception.
///
/// # Arguments
///
/// - `py`: The acquired GIL token used to detach large vector encoding.
/// - `values`: Signed 64-bit values to serialize.
#[pyfunction]
fn tl_encode_long_vector<'py>(
    py: Python<'py>,
    values: &Bound<'py, PyAny>,
) -> PyResult<Bound<'py, PyBytes>> {
    encode_integer_vector(py, values, i64::to_le_bytes)
}

/// Decodes Python `tl_decode_long_vector(data, offset)` into values and a next offset.
///
/// The signed Python offset must fit `usize`; large decoding releases the GIL and malformed input
/// returns a Python exception.
///
/// # Arguments
///
/// - `py`: The acquired GIL token used to detach large vector decoding.
/// - `data`: TL bytes containing a generic long vector.
/// - `offset`: Python-facing signed byte offset that must convert to `usize`.
#[pyfunction]
fn tl_decode_long_vector(
    py: Python<'_>,
    data: &Bound<'_, PyAny>,
    offset: i128,
) -> PyResult<(Py<PyTuple>, usize)> {
    with_vector_payload(data, normalize_offset(offset)?, 8, |payload| {
        if payload.len() <= GIL_RELEASE_THRESHOLD_BYTES {
            let values = payload
                .as_chunks::<8>()
                .0
                .iter()
                .map(|&word| i64::from_le_bytes(word));
            return Ok(PyTuple::new(py, values)?.unbind());
        }
        let values = py.detach(move || decode_i64_vector_payload(payload))?;
        Ok(PyTuple::new(py, values)?.unbind())
    })
}

/// Borrow immutable input or snapshot only the bounded field of an exported buffer
///
/// # Arguments
///
/// - `data`: Python wire buffer or a compatibility sequence of byte values.
/// - `offset`: Offset of the boxed vector within the input.
/// - `width`: Number of bytes per element.
/// - `decode`: Converts a validated immutable payload to its Python result.
fn with_vector_payload(
    data: &Bound<'_, PyAny>,
    offset: usize,
    width: usize,
    decode: impl FnOnce(&[u8]) -> PyResult<Py<PyTuple>>,
) -> PyResult<(Py<PyTuple>, usize)> {
    if !data.is_instance_of::<PyMemoryView>() && !data.is_instance_of::<PyByteArray>() {
        let bytes = data.extract::<Cow<'_, [u8]>>()?;
        let (_, start, next) = decode_vector_layout(&bytes, offset, width)?;
        return Ok((decode(&bytes[start..next])?, next));
    }

    let py = data.py();
    let view = PyMemoryView::from(data)?;
    let buffer = PyUntypedBuffer::get(&view)?;
    let start = offset
        .checked_add(8)
        .filter(|&start| start <= buffer.len_bytes())
        .ok_or_else(|| {
            PyValueError::new_err("TL data ended before the requested value could be decoded")
        })?;
    let view = if buffer.dimensions() == 1 && buffer.item_size() == 1 {
        view
    } else if buffer.is_c_contiguous() {
        view.call_method1(intern!(py, "cast"), ("B",))?
            .cast_into::<PyMemoryView>()?
    } else {
        let bytes = view
            .call_method0(intern!(py, "tobytes"))?
            .cast_into::<PyBytes>()?;
        let (_, start, next) = decode_vector_layout(bytes.as_bytes(), offset, width)?;
        return Ok((decode(&bytes.as_bytes()[start..next])?, next));
    };
    let snapshot = |from: usize, to: usize| -> PyResult<Bound<'_, PyBytes>> {
        let part = view.get_item(PySlice::new(py, from as isize, to as isize, 1))?;
        Ok(part
            .call_method0(intern!(py, "tobytes"))?
            .cast_into::<PyBytes>()?)
    };
    let header = snapshot(offset, start)?;
    let (_, _, next) = vector_bounds(
        read_fixed::<8>(header.as_bytes(), 0)?,
        start,
        buffer.len_bytes(),
        width,
    )?;
    let payload = snapshot(start, next)?;
    Ok((decode(payload.as_bytes())?, next))
}

/// Borrows `length` bytes at `offset` from a TL buffer.
///
/// Returns `ValueError` rather than panicking if the requested range is not present.
///
/// # Arguments
///
/// - `data`: Complete TL input buffer.
/// - `offset`: Byte offset at which the requested range begins.
/// - `length`: Number of bytes to borrow.
pub(crate) fn read_slice(data: &[u8], offset: usize, length: usize) -> PyResult<&[u8]> {
    data.get(offset..offset.saturating_add(length))
        .ok_or_else(|| {
            PyValueError::new_err("TL data ended before the requested value could be decoded")
        })
}

/// Reads an exactly `N`-byte TL field at `offset`.
///
/// Returns `ValueError` for a truncated buffer; its `expect` is safe after `read_slice` verified
/// the length.
///
/// # Arguments
///
/// - `N`: Compile-time fixed width required by the caller.
/// - `data`: Complete TL input buffer.
/// - `offset`: Byte offset at which the fixed-width field begins.
pub(crate) fn read_fixed<const N: usize>(data: &[u8], offset: usize) -> PyResult<[u8; N]> {
    read_slice(data, offset, N).map(|slice| slice.try_into().expect("slice length checked"))
}

/// Calls Python `int.to_bytes(width, "little")` for fixed-width unsigned TL integer fields.
///
/// Propagates Python conversion exceptions and returns `ValueError` for an unexpected width.
///
/// # Arguments
///
/// - `value`: Python integer exposing `to_bytes`.
/// - `width`: Required serialized width in bytes.
fn py_int_to_le_bytes(value: &Bound<'_, PyAny>, width: usize) -> PyResult<Vec<u8>> {
    let bytes = value
        .call_method1("to_bytes", (width, "little"))?
        .extract::<Vec<u8>>()?;
    if bytes.len() != width {
        return Err(PyValueError::new_err("integer width mismatch"));
    }
    Ok(bytes)
}

/// Calls Python `int.from_bytes(bytes, "little")` while holding the supplied GIL token.
///
/// Returns any exception raised while importing or invoking Python builtins.
///
/// # Arguments
///
/// - `py`: The acquired GIL token used to import and invoke Python builtins.
/// - `bytes`: Little-endian bytes to pass to `int.from_bytes`.
fn py_int_from_le_bytes(py: Python<'_>, bytes: &[u8]) -> PyResult<Py<PyAny>> {
    let py_bytes = PyBytes::new(py, bytes);
    let value = py
        .get_type::<PyInt>()
        .call_method1("from_bytes", (py_bytes, "little"))?;
    Ok(value.unbind())
}

/// Serializes signed 32-bit values as a generic boxed TL vector.
///
/// Returns `ValueError` for an unrepresentable count or `MemoryError` on allocation failure.
///
/// # Arguments
///
/// - `values`: Signed 32-bit vector elements to serialize.
#[cfg(test)]
fn encode_i32_vector(values: &[i32]) -> PyResult<Vec<u8>> {
    Python::initialize();
    Python::attach(|py| {
        let items = PyTuple::new(py, values)?;
        Ok(tl_encode_int_vector(py, items.as_any())?
            .as_bytes()
            .to_vec())
    })
}

/// Decodes a generic TL vector of signed 32-bit values at `offset`.
///
/// Returns values with the next offset or Python errors for malformed sizes or allocation failure.
///
/// # Arguments
///
/// - `data`: Complete TL input buffer.
/// - `offset`: Byte offset at which the generic vector begins.
#[cfg(test)]
fn decode_i32_vector(data: &[u8], offset: usize) -> PyResult<(Vec<i32>, usize)> {
    let (_, payload_offset, next_offset) = decode_vector_layout(data, offset, 4)?;
    Ok((
        decode_i32_vector_payload(&data[payload_offset..next_offset])?,
        next_offset,
    ))
}

/// Decodes the validated payload of a signed 32-bit vector without copying its input
///
/// # Arguments
///
/// - `payload`: Validated vector element bytes with a length divisible by four
fn decode_i32_vector_payload(payload: &[u8]) -> PyResult<Vec<i32>> {
    let count = payload.len() / 4;
    validate_vector_allocation(count, size_of::<i32>())?;
    let mut values = Vec::new();
    values
        .try_reserve_exact(count)
        .map_err(|_| PyMemoryError::new_err("failed to allocate TL vector"))?;
    values.extend(
        payload
            .as_chunks::<4>()
            .0
            .iter()
            .map(|&bytes| i32::from_le_bytes(bytes)),
    );
    Ok(values)
}

/// Serializes signed 64-bit values as a generic boxed TL vector.
///
/// Returns `ValueError` for an unrepresentable count or `MemoryError` on allocation failure.
///
/// # Arguments
///
/// - `values`: Signed 64-bit vector elements to serialize.
#[cfg(test)]
fn encode_i64_vector(values: &[i64]) -> PyResult<Vec<u8>> {
    Python::initialize();
    Python::attach(|py| {
        let items = PyTuple::new(py, values)?;
        Ok(tl_encode_long_vector(py, items.as_any())?
            .as_bytes()
            .to_vec())
    })
}

/// Append a boxed long vector without staging separate wire bytes for service messages
///
/// # Arguments
///
/// - `output`: Destination constructor or standalone vector buffer.
/// - `values`: Validated signed 64-bit values.
fn append_i64_vector(output: &mut Vec<u8>, values: &[i64]) -> PyResult<()> {
    let capacity = checked_vector_capacity(values.len(), 8)?;
    output
        .try_reserve_exact(capacity)
        .map_err(|_| PyMemoryError::new_err("failed to allocate TL vector"))?;
    output.extend_from_slice(&TL_VECTOR_CONSTRUCTOR_ID.to_le_bytes());
    output.extend_from_slice(&(values.len() as i32).to_le_bytes());
    for value in values {
        output.extend_from_slice(&value.to_le_bytes());
    }
    Ok(())
}

/// Decodes a generic TL vector of signed 64-bit values at `offset`.
///
/// Returns values with the next offset or Python errors for malformed sizes or allocation failure.
///
/// # Arguments
///
/// - `data`: Complete TL input buffer.
/// - `offset`: Byte offset at which the generic vector begins.
#[cfg(test)]
fn decode_i64_vector(data: &[u8], offset: usize) -> PyResult<(Vec<i64>, usize)> {
    let (_, payload_offset, next_offset) = decode_vector_layout(data, offset, 8)?;
    Ok((
        decode_i64_vector_payload(&data[payload_offset..next_offset])?,
        next_offset,
    ))
}

/// Decodes the validated payload of a signed 64-bit vector without copying its input
///
/// # Arguments
///
/// - `payload`: Validated vector element bytes with a length divisible by eight
fn decode_i64_vector_payload(payload: &[u8]) -> PyResult<Vec<i64>> {
    let count = payload.len() / 8;
    validate_vector_allocation(count, size_of::<i64>())?;
    let mut values = Vec::new();
    values
        .try_reserve_exact(count)
        .map_err(|_| PyMemoryError::new_err("failed to allocate TL vector"))?;
    values.extend(
        payload
            .as_chunks::<8>()
            .0
            .iter()
            .map(|&bytes| i64::from_le_bytes(bytes)),
    );
    Ok(values)
}

/// Validates a generic vector header and returns its count, payload start and next offset.
///
/// Returns `ValueError` for a wrong constructor, negative/excessive count or arithmetic overflow.
/// The subtraction used to calculate remaining bytes cannot underflow: the preceding checked
/// header slice exists only when `payload_offset <= data.len()`. This function has no panic path
/// for externally supplied `data`; its `expect` calls follow exact-width checked slices.
///
/// # Arguments
///
/// - `data`: Complete TL input buffer.
/// - `offset`: Byte offset at which the vector constructor id starts.
/// - `element_width`: Nonzero byte width of one decoded element; callers use 4 or 8. A zero width
///   would panic in the remaining-bytes division and is therefore an internal precondition.
fn decode_vector_layout(
    data: &[u8],
    offset: usize,
    element_width: usize,
) -> PyResult<(usize, usize, usize)> {
    let payload_offset = offset
        .checked_add(8)
        .ok_or_else(|| PyValueError::new_err("TL vector header offset overflow"))?;
    vector_bounds(
        read_fixed::<8>(data, offset)?,
        payload_offset,
        data.len(),
        element_width,
    )
}

/// Validate the signed vector count against the complete enclosing buffer before allocating values
///
/// # Arguments
///
/// - `header`: Exact vector constructor and count words.
/// - `payload_offset`: Checked position immediately after the header.
/// - `input_length`: Size of the enclosing wire buffer.
/// - `element_width`: Byte size of a single encoded integer.
fn vector_bounds(
    header: [u8; 8],
    payload_offset: usize,
    input_length: usize,
    element_width: usize,
) -> PyResult<(usize, usize, usize)> {
    let constructor_id = u32::from_le_bytes(header[..4].try_into().expect("header width checked"));
    if constructor_id != TL_VECTOR_CONSTRUCTOR_ID {
        return Err(PyValueError::new_err(format!(
            "expected Vector constructor, got 0x{constructor_id:08x}",
        )));
    }
    let count = i32::from_le_bytes(header[4..].try_into().expect("header width checked"));
    if count < 0 {
        return Err(PyValueError::new_err("TL vector count cannot be negative"));
    }
    let count = count as usize;
    let remaining = input_length - payload_offset;
    if count > remaining / element_width {
        return Err(PyValueError::new_err(
            "vector count exceeds remaining payload",
        ));
    }
    let payload_length = count
        .checked_mul(element_width)
        .ok_or_else(|| PyValueError::new_err("TL vector payload length overflow"))?;
    let next_offset = payload_offset
        .checked_add(payload_length)
        .ok_or_else(|| PyValueError::new_err("TL vector payload offset overflow"))?;
    Ok((count, payload_offset, next_offset))
}

/// Converts the Python-facing signed offset to a safe Rust index.
///
/// Returns `ValueError` for negative or unrepresentable offsets.
///
/// # Arguments
///
/// - `offset`: Python-facing signed byte offset to convert.
fn normalize_offset(offset: i128) -> PyResult<usize> {
    usize::try_from(offset).map_err(|_| {
        PyValueError::new_err("TL data ended before the requested value could be decoded")
    })
}

/// Checks that a decoded vector's requested allocation fits the platform's `isize` limit.
///
/// Returns `ValueError` before allocation on overflow or an excessive capacity.
///
/// # Arguments
///
/// - `count`: Number of vector elements requested by decoded wire data.
/// - `element_width`: Byte width of one element used for capacity calculation.
fn validate_vector_allocation(count: usize, element_width: usize) -> PyResult<()> {
    let capacity = count
        .checked_mul(element_width)
        .ok_or_else(|| PyValueError::new_err("TL vector capacity overflow"))?;
    if capacity > isize::MAX as usize {
        return Err(PyValueError::new_err("TL vector capacity overflow"));
    }
    Ok(())
}

/// Computes encoder capacity including the eight-byte TL vector header.
///
/// Returns `ValueError` when the count cannot fit signed TL `int` or the capacity is excessive.
///
/// # Arguments
///
/// - `count`: Number of vector elements to encode.
/// - `element_width`: Byte width of one serialized element.
fn checked_vector_capacity(count: usize, element_width: usize) -> PyResult<usize> {
    if count > i32::MAX as usize {
        return Err(PyValueError::new_err("vector count exceeds i32 limit"));
    }
    let capacity = count
        .checked_mul(element_width)
        .and_then(|payload_length| payload_length.checked_add(8))
        .ok_or_else(|| PyValueError::new_err("TL vector capacity overflow"))?;
    if capacity > isize::MAX as usize {
        return Err(PyValueError::new_err("TL vector capacity overflow"));
    }
    Ok(capacity)
}

/// Unit tests for TL primitives, vectors and generated native fast paths.
#[cfg(test)]
mod tests {
    use std::alloc::{GlobalAlloc, Layout, System};
    use std::cell::Cell;

    use super::*;

    thread_local! {
        static ALLOCATED_BYTES: Cell<Option<usize>> = const { Cell::new(None) };
    }

    struct CountingAllocator;

    // Only the measuring test thread records allocations, other tests use System unchanged
    unsafe impl GlobalAlloc for CountingAllocator {
        unsafe fn alloc(&self, layout: Layout) -> *mut u8 {
            let pointer = unsafe { System.alloc(layout) };
            let _ = ALLOCATED_BYTES.try_with(|total| {
                if let Some(bytes) = total.get() {
                    total.set(Some(bytes.saturating_add(layout.size())));
                }
            });
            pointer
        }

        unsafe fn dealloc(&self, pointer: *mut u8, layout: Layout) {
            unsafe { System.dealloc(pointer, layout) };
        }
    }

    #[global_allocator]
    static TEST_ALLOCATOR: CountingAllocator = CountingAllocator;

    #[test]
    /// Upload and container encoders should only allocate payload-sized storage in the returned Python bytes
    fn large_payloads_do_not_require_rust_staging_buffers() {
        Python::initialize();
        Python::attach(|py| {
            let payload = vec![0xA5; 512 * 1024];
            let bytes = PyBytes::new(py, &payload);
            let view = PyMemoryView::from(&bytes).unwrap();
            let upload = (7_i64, 3_i32, view).into_pyobject(py).unwrap();
            let messages = (
                (17_i64, 1_i32, &bytes),
                (19_i64, 2_i32, PyBytes::new(py, b"body")),
            )
                .into_pyobject(py)
                .unwrap();
            let container = (messages,).into_pyobject(py).unwrap();
            for (constructor, values, start) in
                [(0xb304_a621, &upload, 20), (0x73f1_f8dc, &container, 24)]
            {
                tl_fast_encode(constructor, values, true).unwrap().unwrap();
                ALLOCATED_BYTES.set(Some(0));
                let result = tl_fast_encode(constructor, values, true).unwrap().unwrap();
                let allocated = ALLOCATED_BYTES.replace(None).unwrap();
                assert_eq!(
                    &result.as_bytes()[start..start + payload.len()],
                    payload.as_slice()
                );
                assert!(
                    allocated < payload.len() / 4,
                    "allocated {allocated} Rust bytes for constructor {constructor:#x}"
                );
            }
        });
    }

    #[test]
    /// Checks that repeated primitive-vector bindings allocate by values rather than input padding
    fn python_vector_bindings_allocate_for_values_only() {
        Python::initialize();
        Python::attach(|py| {
            let decoders = [
                (wrap_pyfunction!(tl_decode_int_vector, py).unwrap(), 4),
                (wrap_pyfunction!(tl_decode_long_vector, py).unwrap(), 8),
            ];
            for (decoder, width) in decoders {
                for count in [0_usize, 3] {
                    for repetitions in [32, 64] {
                        for padding in [32 * 1024, 64 * 1024] {
                            let mut buffer = vec![0xA5; 3];
                            for _ in 0..repetitions {
                                buffer.extend_from_slice(&TL_VECTOR_CONSTRUCTOR_ID.to_le_bytes());
                                buffer.extend_from_slice(&(count as i32).to_le_bytes());
                                for value in [-65_537_i64, 0x10203, -7].iter().take(count) {
                                    buffer.extend_from_slice(&value.to_le_bytes()[..width]);
                                }
                            }
                            buffer.resize(buffer.len() + padding, 0x5A);
                            let bytes = PyBytes::new(py, &buffer);
                            let view = PyMemoryView::from(&bytes).unwrap();
                            let mutable = PyByteArray::new(py, &buffer);
                            for (data, overhead) in [
                                (bytes.as_any(), 64),
                                (view.as_any(), 256),
                                (mutable.as_any(), 256),
                            ] {
                                decoder.call1((data, 3)).unwrap();
                                ALLOCATED_BYTES.set(Some(0));
                                let mut succeeded = true;
                                for index in 0..repetitions {
                                    let offset = 3 + index * (8 + count * width);
                                    succeeded &= decoder.call1((data, offset)).is_ok();
                                }
                                let allocated = ALLOCATED_BYTES.replace(None).unwrap();
                                assert!(succeeded);
                                assert!(
                                    allocated <= repetitions * (count * width + overhead),
                                    "width={width}, count={count}, repetitions={repetitions}, padding={padding}, allocated={allocated}"
                                );
                            }
                        }
                    }
                }
            }
        });
    }

    #[test]
    /// Checks fixed-width integer codec round-trips.
    fn integers_roundtrip() {
        let int = tl_encode_int(-123456);
        assert_eq!(tl_decode_int(&int, 0).unwrap(), (-123456, 4));
        let uint = tl_encode_uint(0xf1234567);
        assert_eq!(tl_decode_uint(&uint, 0).unwrap(), (0xf1234567, 4));
        let long = tl_encode_long(-123456789012345678);
        assert_eq!(tl_decode_long(&long, 0).unwrap(), (-123456789012345678, 8));
    }

    #[test]
    /// Checks short TL bytes and strings round-trip with four-byte padding.
    fn bytes_and_string_roundtrip_with_padding() {
        Python::initialize();
        Python::attach(|py| {
            let encoded = tl_encode_bytes(&PyBytes::new(py, b"telegram")).unwrap();
            assert_eq!(encoded.as_bytes().len() % 4, 0);
            assert_eq!(
                tl_decode_bytes(encoded.as_bytes(), 0).unwrap(),
                (b"telegram".as_slice(), 12)
            );
            let encoded = tl_encode_string(py, "telegram").unwrap();
            assert_eq!(
                tl_decode_string(encoded.as_bytes(), 0).unwrap(),
                ("telegram", 12)
            );
        });
    }

    #[test]
    /// Checks the three-byte TL long-length header with a payload above 253 bytes.
    fn large_bytes_header_roundtrips() {
        let payload = vec![7; 300];
        let mut encoded = Vec::new();
        append_tl_bytes(&mut encoded, &payload).unwrap();
        assert_eq!(encoded[0], 254);
        assert_eq!(
            tl_decode_bytes(&encoded, 0).unwrap(),
            (payload.as_slice(), 304)
        );
    }

    #[test]
    /// Checks 32-bit and 64-bit generic vector round-trips.
    fn vectors_roundtrip() {
        let int_values = vec![-1, 0, 1, 2];
        let encoded = encode_i32_vector(&int_values).unwrap();
        assert_eq!(decode_i32_vector(&encoded, 0).unwrap(), (int_values, 24));

        let long_values = vec![-1, 0, 1, 1_i64 << 40];
        let encoded = encode_i64_vector(&long_values).unwrap();
        assert_eq!(decode_i64_vector(&encoded, 0).unwrap(), (long_values, 40));
    }

    #[test]
    /// Ensures vector decoders reject counts exceeding the available payload.
    fn vector_decoders_reject_counts_exceeding_remaining_payload() {
        Python::initialize();
        let mut encoded = TL_VECTOR_CONSTRUCTOR_ID.to_le_bytes().to_vec();
        encoded.extend_from_slice(&2_i32.to_le_bytes());
        encoded.extend_from_slice(&[0; 7]);
        assert!(
            decode_i32_vector(&encoded, 0)
                .unwrap_err()
                .to_string()
                .contains("vector count exceeds remaining payload")
        );

        let mut encoded = TL_VECTOR_CONSTRUCTOR_ID.to_le_bytes().to_vec();
        encoded.extend_from_slice(&2_i32.to_le_bytes());
        encoded.extend_from_slice(&[0; 15]);
        assert!(
            decode_i64_vector(&encoded, 0)
                .unwrap_err()
                .to_string()
                .contains("vector count exceeds remaining payload")
        );
    }

    #[test]
    /// Ensures encoder and decoder allocation limits reject overflowing capacities.
    fn vector_capacity_rejects_i32_count_overflow() {
        Python::initialize();
        assert!(
            checked_vector_capacity(i32::MAX as usize + 1, 4)
                .unwrap_err()
                .to_string()
                .contains("vector count exceeds i32 limit")
        );
        assert!(
            validate_vector_allocation(usize::MAX, 8)
                .unwrap_err()
                .to_string()
                .contains("TL vector capacity overflow")
        );
    }

    #[test]
    /// Ensures vector decoders return the offset before unrelated trailing bytes.
    fn vector_decoders_preserve_trailing_bytes() {
        let prefix = b"pre";
        let int_values = vec![-2, 0, 3];
        let encoded = encode_i32_vector(&int_values).unwrap();
        let mut data = prefix.to_vec();
        data.extend_from_slice(&encoded);
        data.extend_from_slice(b"trailing");
        assert_eq!(
            decode_i32_vector(&data, prefix.len()).unwrap(),
            (int_values, prefix.len() + encoded.len())
        );

        let long_values = vec![-(1_i64 << 40), 0, 1_i64 << 40];
        let encoded = encode_i64_vector(&long_values).unwrap();
        let mut data = prefix.to_vec();
        data.extend_from_slice(&encoded);
        data.extend_from_slice(b"trailing");
        assert_eq!(
            decode_i64_vector(&data, prefix.len()).unwrap(),
            (long_values, prefix.len() + encoded.len())
        );
    }

    #[test]
    /// Guards the generated fast-path table against empty or duplicate constructor entries
    fn generated_fast_path_table_has_unique_constructors() {
        assert!(!crate::generated_tl::FAST_CONSTRUCTORS.is_empty());
        let mut ids = crate::generated_tl::FAST_CONSTRUCTORS
            .iter()
            .map(|spec| spec.constructor_id)
            .collect::<Vec<_>>();
        ids.sort_unstable();
        ids.dedup();
        assert_eq!(ids.len(), crate::generated_tl::FAST_CONSTRUCTORS.len());
    }

    #[test]
    /// Exercises generated fast encode/decode paths for upload parts and long vectors.
    fn generated_upload_part_and_vector_service_roundtrip() {
        Python::initialize();
        Python::attach(|py| {
            let values = PyTuple::new(
                py,
                [
                    0x0102_0304_0506_0708_i64.into_py_any(py).unwrap(),
                    7_i32.into_py_any(py).unwrap(),
                    PyBytes::new(py, b"part").into_any().unbind(),
                ],
            )
            .unwrap();
            let encoded = tl_fast_encode(0xb304_a621, &values, true).unwrap().unwrap();
            let encoded = encoded.as_bytes();
            assert_eq!(&encoded[..4], &0xb304_a621_u32.to_le_bytes());
            let (decoded, offset) = tl_fast_decode(py, 0xb304_a621, encoded, 0, true)
                .unwrap()
                .unwrap();
            let decoded = decoded.bind(py);
            assert_eq!(offset, encoded.len());
            assert_eq!(
                decoded.get_item(0).unwrap().extract::<i64>().unwrap(),
                0x0102_0304_0506_0708
            );
            assert_eq!(decoded.get_item(1).unwrap().extract::<i32>().unwrap(), 7);
            assert_eq!(
                decoded.get_item(2).unwrap().extract::<Vec<u8>>().unwrap(),
                b"part"
            );

            let msg_ids = PyTuple::new(py, [-1_i64, 2_i64, 1_i64 << 40]).unwrap();
            let values = PyTuple::new(py, [msg_ids.into_any().unbind()]).unwrap();
            let encoded = tl_fast_encode(0x62d6_b459, &values, true).unwrap().unwrap();
            let encoded = encoded.as_bytes();
            let (decoded, offset) = tl_fast_decode(py, 0x62d6_b459, encoded, 0, true)
                .unwrap()
                .unwrap();
            let decoded = decoded.bind(py);
            assert_eq!(offset, encoded.len());
            assert_eq!(
                decoded.get_item(0).unwrap().extract::<Vec<i64>>().unwrap(),
                vec![-1, 2, 1_i64 << 40]
            );
        });
    }

    #[test]
    /// Ensures generated decoding rejects wrong constructors, truncation and overflowing offsets.
    fn generated_fast_decoder_rejects_wrong_constructor_and_truncation() {
        Python::initialize();
        Python::attach(|py| {
            let wrong = 0_u32.to_le_bytes();
            assert!(
                tl_fast_decode(py, 0x62d6_b459, &wrong, 0, true)
                    .unwrap_err()
                    .to_string()
                    .contains("expected constructor")
            );
            let truncated = 0x62d6_b459_u32.to_le_bytes();
            assert!(tl_fast_decode(py, 0x62d6_b459, &truncated, 0, true).is_err());
            assert!(tl_fast_decode(py, 0xf35c_6d01, &[], usize::MAX as i128, false).is_err());
        });
    }
}
