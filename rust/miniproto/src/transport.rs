//! Stateful native codecs for Telegram TCP abridged, intermediate, padded-intermediate and full frames.
//!
//! `miniproto._native.TransportCodec` accepts fragmented input and emits payload, quick-ACK and transport-error events. Its framing validation raises `ValueError`, which the Python adapter converts to `ProtocolValidationError` on receive and `TransportError` on encode. PyO3 conversion errors propagate unchanged.
//! `FramePump` uses no Python objects. Its Python wrappers remain attached during parsing, encoding and result conversion, holding the GIL on GIL-enabled builds. Quick-ACK hashing can detach for large packets.

use pyo3::IntoPyObjectExt;
use pyo3::exceptions::PyValueError;
use pyo3::prelude::*;
use pyo3::sync::MutexExt;
use pyo3::types::{PyBytes, PyModule};
use pyo3::wrap_pyfunction;
use std::sync::Mutex;
use std::sync::atomic::{AtomicU32, Ordering};

use crate::crypto::{
    detach_if_large, mtproto_auth_key_id_raw, mtproto_decrypt_payload_raw,
    mtproto_message_key_large_raw,
};

/// Abridged header byte that introduces its three-byte word-length form.
const ABRIDGED_LONG_MARKER: u8 = 0x7f;
/// Wire bit that asks the peer to return a quick-ACK token.
const QUICK_ACK_MASK: u32 = 0x8000_0000;
/// Padded-intermediate payload marker identifying a quick-ACK response.
const PADDED_QUICK_ACK_MARKER: [u8; 4] = [0xff; 4];
/// Maximum random padding bytes allowed by padded-intermediate TCP framing.
const MAX_TRANSPORT_PADDING: usize = 15;
/// Full framing adds the total length, sequence number and CRC32
const FULL_OVERHEAD: usize = 12;
/// Largest drained receive-buffer allocation retained for later chunks.
const RETAINED_BUFFER_LIMIT: usize = 1024 * 1024;
/// Python `feed_data` event tuple: kind, payload, numeric detail, quick-ACK request flag.
type PythonFrameEvent<'py> = (u8, Bound<'py, PyBytes>, i64, bool);

/// Registers Python `TransportCodec` and `quick_ack_token` on `miniproto._native`.
///
/// Returns a PyO3 exception if either export cannot be installed.
///
/// # Arguments
///
/// - `m`: The Python extension module receiving the transport exports.
pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<TransportCodec>()?;
    m.add_function(wrap_pyfunction!(quick_ack_token, m)?)?;
    Ok(())
}

/// Computes the flagged quick-ACK token for Python `quick_ack_token`.
///
/// The 256-byte `auth_key` and nonempty encrypted portion of `encrypted_packet` are validated.
/// Returns the token with the quick-ACK bit set or `ValueError` for invalid packet/key input.
///
/// # Arguments
///
/// - `py`: Acquired Python token used to detach hashing for sufficiently large packets.
/// - `auth_key`: 256-byte MTProto authorization key used by the quick-ACK hash schedule.
/// - `encrypted_packet`: Complete client-to-server packet whose decrypted and padded payload determines the token.
#[pyfunction]
fn quick_ack_token(
    py: Python<'_>,
    auth_key: std::borrow::Cow<'_, [u8]>,
    encrypted_packet: std::borrow::Cow<'_, [u8]>,
) -> PyResult<u32> {
    let work_bytes = auth_key.len().saturating_add(encrypted_packet.len());
    detach_if_large(py, work_bytes, move || {
        quick_ack_token_raw(&auth_key, &encrypted_packet)
    })
}

/// Computes a quick-ACK token without Python argument conversion or GIL interaction.
///
/// # Arguments
///
/// - `auth_key`: 256-byte MTProto authorization key used by the quick-ACK hash schedule.
/// - `encrypted_packet`: Complete client-to-server packet whose decrypted and padded payload determines the token.
fn quick_ack_token_raw(auth_key: &[u8], encrypted_packet: &[u8]) -> PyResult<u32> {
    if auth_key.len() != 256 {
        return Err(PyValueError::new_err("MTProto auth_key must be 256 bytes"));
    }
    if encrypted_packet.len() < 72 {
        return Err(PyValueError::new_err(
            "MTProto packet must contain an encrypted portion",
        ));
    }
    if encrypted_packet[..8] != mtproto_auth_key_id_raw(auth_key)? {
        return Err(PyValueError::new_err(
            "encrypted MTProto auth_key_id does not match auth_key",
        ));
    }
    let plaintext = mtproto_decrypt_payload_raw(
        auth_key,
        &encrypted_packet[8..24],
        &encrypted_packet[24..],
        true,
    )?;
    let digest = mtproto_message_key_large_raw(auth_key, &plaintext, true);
    Ok(u32::from_le_bytes([digest[0], digest[1], digest[2], digest[3]]) | QUICK_ACK_MASK)
}

/// Supported Telegram TCP framing modes selected by their Python wire-name strings.
#[derive(Clone, Copy, Debug, Eq, PartialEq)]
enum TransportMode {
    /// TCP abridged framing with a word-count prefix.
    Abridged,
    /// TCP intermediate framing with a four-byte byte-count prefix.
    Intermediate,
    /// Intermediate framing with up to 15 random padding bytes.
    PaddedIntermediate,
    /// Full framing with per-direction sequence numbers and CRC32
    Full,
}

impl TransportMode {
    /// Parses one Python transport mode name into its internal framing strategy.
    ///
    /// Returns `ValueError` for unsupported values.
    ///
    /// # Arguments
    ///
    /// - `value`: Python transport mode name to map to a framing variant.
    fn parse(value: &str) -> PyResult<Self> {
        match value {
            "tcp_abridged" => Ok(Self::Abridged),
            "tcp_intermediate" => Ok(Self::Intermediate),
            "tcp_padded_intermediate" => Ok(Self::PaddedIntermediate),
            "tcp_full" => Ok(Self::Full),
            _ => Err(PyValueError::new_err(format!(
                "unsupported transport mode: {value:?}"
            ))),
        }
    }
}

/// One native frame-pump result before it is converted to a Python return shape.
#[derive(Debug, Eq, PartialEq)]
enum FrameEvent<T> {
    /// A complete MTProto payload and whether the peer requested a quick ACK.
    Payload {
        /// Complete transport payload with padding removed where relevant.
        payload: T,
        /// Whether the inbound header requested a quick-ACK response.
        quick_ack_requested: bool,
    },
    /// A quick-ACK token received from the peer.
    ///
    /// The contained `u32` is the wire token, including its quick-ACK mask bit.
    QuickAck(u32),
    /// A negative MTProto transport error received in its dedicated wire form.
    ///
    /// The contained `i32` is the peer-provided negative transport error code.
    TransportError(i32),
}

/// Result of inspecting the current frame at the front of a receive chunk
enum Parsed<'a> {
    /// The parser must wait for more bytes
    Incomplete(
        /// Minimum total byte count required to inspect the next field or complete the frame
        usize,
    ),
    /// A complete frame passed all validation
    Complete(
        /// Validated event borrowing bytes from the current input
        FrameEvent<&'a [u8]>,
        /// Exact number of wire bytes consumed
        usize,
    ),
}

/// Python-visible incremental TCP framing codec, exported as `miniproto._native.TransportCodec`.
#[pyclass(frozen, module = "miniproto._native")]
struct TransportCodec {
    /// Stateful native parser and encoder backing this Python object.
    decoder: Mutex<FramePump>,
    /// Outgoing framing state, independent of the receive lock
    encoder: FrameEncoder,
}

#[pymethods]
impl TransportCodec {
    #[new]
    /// Creates `TransportCodec(mode, max_payload_size, server_side=False)`.
    ///
    /// An unsupported `mode` or zero payload bound raises `ValueError`. A negative bound or one larger than `usize` raises `OverflowError` during PyO3 conversion.
    ///
    /// # Arguments
    ///
    /// - `mode`: One of the supported Python TCP mode names.
    /// - `max_payload_size`: Positive upper bound for decoded application payload bytes.
    /// - `server_side`: Whether inbound quick-ACK request bits remain payload metadata instead of
    ///   being interpreted as quick-ACK response frames.
    #[pyo3(signature = (mode, max_payload_size, server_side=false))]
    fn new(mode: &str, max_payload_size: usize, server_side: bool) -> PyResult<Self> {
        let mode = TransportMode::parse(mode)?;
        Ok(Self {
            decoder: Mutex::new(FramePump::new(mode, max_payload_size, server_side)?),
            encoder: FrameEncoder::new(mode, max_payload_size),
        })
    }

    /// Encodes Python `encode_packet(payload, quick_ack=False)` into a single TCP frame.
    ///
    /// Returns `ValueError` for empty, misaligned or oversized payloads, an unsupported quick ACK, length overflow or operating-system randomness failure in padded mode.
    ///
    /// # Arguments
    ///
    /// - `py`: Attached interpreter used to allocate the contiguous output.
    /// - `payload`: Complete MTProto payload to frame.
    /// - `quick_ack`: Whether to set the outbound quick-ACK request bit where the mode supports it.
    #[pyo3(signature = (payload, quick_ack=false))]
    fn encode_packet<'py>(
        &self,
        py: Python<'py>,
        payload: &[u8],
        quick_ack: bool,
    ) -> PyResult<Bound<'py, PyBytes>> {
        self.encoder.encode_bytes(py, payload, quick_ack)
    }

    /// Return the framing bytes on either side of an immutable payload for a vectored write
    ///
    /// Shares all validation and TCP sequence state with `encode_packet`.
    ///
    /// # Arguments
    ///
    /// - `py`: Attached interpreter used to allocate only the header and trailer.
    /// - `payload`: Unframed MTProto packet whose bytes will be written between the returned parts.
    /// - `quick_ack`: Whether to request an early transport acknowledgement.
    #[pyo3(signature = (payload, quick_ack=false))]
    fn encode_envelope<'py>(
        &self,
        py: Python<'py>,
        payload: &[u8],
        quick_ack: bool,
    ) -> PyResult<(Bound<'py, PyBytes>, Bound<'py, PyBytes>)> {
        self.encoder.frame(payload, quick_ack, |header, trailer| {
            Ok((PyBytes::new(py, header), PyBytes::new(py, trailer)))
        })
    }

    /// Feeds Python `feed_data(data)` and returns tagged native event tuples.
    ///
    /// Tuple kinds are `0` payload, `1` quick ACK and `2` negative transport error. It preserves
    /// incomplete trailing bytes for the next call and raises Python errors for invalid framing.
    ///
    /// # Arguments
    ///
    /// - `py`: Attached interpreter used to copy complete payloads into immutable Python bytes.
    /// - `data`: Newly received TCP bytes, possibly ending mid-frame.
    fn feed_data<'py>(&self, py: Python<'py>, data: &[u8]) -> PyResult<Vec<PythonFrameEvent<'py>>> {
        self.decoder
            .lock_py_attached(py)
            .map_err(|_| PyValueError::new_err("transport decoder lock poisoned"))?
            .feed(data, |event| {
                Ok(match event {
                    FrameEvent::Payload {
                        payload,
                        quick_ack_requested,
                    } => (0, PyBytes::new(py, payload), 0, quick_ack_requested),
                    FrameEvent::QuickAck(token) => {
                        (1, PyBytes::new(py, &[]), i64::from(token), false)
                    }
                    FrameEvent::TransportError(code) => {
                        (2, PyBytes::new(py, &[]), i64::from(code), false)
                    }
                })
            })
    }

    /// Feeds client-side `feed_transport_data(data)` and returns bytes or integer Python events
    ///
    /// # Arguments
    ///
    /// - `py`: Attached interpreter used to create each event directly from its validated wire slice.
    /// - `data`: Newly received TCP bytes, possibly ending mid-frame.
    fn feed_transport_data<'py>(
        &self,
        py: Python<'py>,
        data: &[u8],
    ) -> PyResult<Vec<Bound<'py, PyAny>>> {
        self.decoder
            .lock_py_attached(py)
            .map_err(|_| PyValueError::new_err("transport decoder lock poisoned"))?
            .feed(data, |event| match event {
                FrameEvent::Payload { payload, .. } => Ok(PyBytes::new(py, payload).into_any()),
                FrameEvent::QuickAck(token) => token.into_bound_py_any(py),
                FrameEvent::TransportError(code) => code.into_bound_py_any(py),
            })
    }
}

/// Outgoing framing parameters and per-connection sequence state
struct FrameEncoder {
    /// TCP framing mode selected for this connection.
    mode: TransportMode,
    /// Upper bound for the unframed payload size.
    max_payload_size: usize,
    /// Next full frame number, independent of MTProto message sequence numbers
    next_sequence: AtomicU32,
}

/// Parser retaining incomplete input without accessing Python objects
struct FramePump {
    /// Framing variant used for every operation.
    mode: TransportMode,
    /// Maximum permitted decoded MTProto payload size.
    max_payload_size: usize,
    /// Whether inbound quick-ACK request bits represent payload frames rather than ACK responses.
    server_side: bool,
    /// Accumulated unconsumed receive bytes.
    buffer: Vec<u8>,
    /// Number of bytes needed in a partial frame before another parse can make progress
    required: usize,
    /// Expected inbound full frame number for this TCP connection
    next_sequence: u32,
}

impl FramePump {
    /// Creates a framed-stream pump after validating its positive payload limit.
    ///
    /// Returns `ValueError` for zero `max_payload_size`.
    ///
    /// # Arguments
    ///
    /// - `mode`: Internal TCP framing strategy for this pump.
    /// - `max_payload_size`: Positive upper bound for decoded application payload bytes.
    /// - `server_side`: Whether quick-ACK request bits are decoded as payload metadata.
    fn new(mode: TransportMode, max_payload_size: usize, server_side: bool) -> PyResult<Self> {
        if max_payload_size == 0 {
            return Err(PyValueError::new_err("max_payload_size must be positive"));
        }
        Ok(Self {
            mode,
            max_payload_size,
            server_side,
            buffer: Vec::new(),
            required: 0,
            next_sequence: 0,
        })
    }
}

impl FrameEncoder {
    /// Initialize a fresh connection with outbound sequence number zero
    ///
    /// # Arguments
    ///
    /// - `mode`: Transport mode selected for this connection.
    /// - `max_payload_size`: Upper bound in bytes before adding framing or transport padding.
    fn new(mode: TransportMode, max_payload_size: usize) -> Self {
        Self {
            mode,
            max_payload_size,
            next_sequence: AtomicU32::new(0),
        }
    }

    /// Build the complete frame in its Python output allocation
    ///
    /// # Arguments
    ///
    /// - `py`: Attached interpreter owning the output bytes.
    /// - `payload`: Unframed MTProto packet.
    /// - `quick_ack`: Whether to request an early acknowledgement for this packet.
    fn encode_bytes<'py>(
        &self,
        py: Python<'py>,
        payload: &[u8],
        quick_ack: bool,
    ) -> PyResult<Bound<'py, PyBytes>> {
        self.frame(payload, quick_ack, |header, trailer| {
            let trailer_start = header.len() + payload.len();
            PyBytes::new_with(py, trailer_start + trailer.len(), |output| {
                output[..header.len()].copy_from_slice(header);
                output[header.len()..trailer_start].copy_from_slice(payload);
                output[trailer_start..].copy_from_slice(trailer);
                Ok(())
            })
        })
    }

    /// Validate one packet and produce its wire prefix and suffix without copying the payload
    ///
    /// # Arguments
    ///
    /// - `T`: Output representation chosen by the caller.
    /// - `payload`: Unframed MTProto packet.
    /// - `quick_ack`: Whether to request an acknowledgement where supported.
    /// - `finish`: Constructs a complete frame or separate framing bytes from the same envelope.
    fn frame<T>(
        &self,
        payload: &[u8],
        quick_ack: bool,
        finish: impl FnOnce(&[u8], &[u8]) -> PyResult<T>,
    ) -> PyResult<T> {
        if payload.len() > self.max_payload_size {
            return Err(PyValueError::new_err(
                "transport payload exceeds configured maximum",
            ));
        }
        if payload.is_empty() || !payload.len().is_multiple_of(4) {
            return Err(PyValueError::new_err(
                "transport payload length must be positive and divisible by 4",
            ));
        }
        match self.mode {
            TransportMode::Abridged => {
                let words = payload.len() / 4;
                if words > 0xff_ffff {
                    return Err(PyValueError::new_err("tcp abridged payload is too large"));
                }
                let flag = if quick_ack { 0x80 } else { 0 };
                if words < usize::from(ABRIDGED_LONG_MARKER) {
                    finish(&[words as u8 | flag], &[])
                } else {
                    let header = ((words as u32) << 8) | u32::from(ABRIDGED_LONG_MARKER | flag);
                    finish(&header.to_le_bytes(), &[])
                }
            }
            TransportMode::Intermediate | TransportMode::PaddedIntermediate => {
                let mut random = [0_u8; MAX_TRANSPORT_PADDING + 1];
                if self.mode == TransportMode::PaddedIntermediate {
                    // Reserve the first byte for length so padding bytes stay independent of it
                    getrandom::fill(&mut random).map_err(|error| {
                        PyValueError::new_err(format!("OS random failed: {error}"))
                    })?;
                }
                let padding_length = usize::from(random[0] & MAX_TRANSPORT_PADDING as u8);
                let length = payload
                    .len()
                    .checked_add(padding_length)
                    .filter(|&value| value <= i32::MAX as usize)
                    .ok_or_else(|| {
                        PyValueError::new_err("tcp intermediate payload is too large")
                    })?;
                let header = length as u32 | if quick_ack { QUICK_ACK_MASK } else { 0 };
                finish(&header.to_le_bytes(), &random[1..1 + padding_length])
            }
            TransportMode::Full => {
                if quick_ack {
                    return Err(PyValueError::new_err(
                        "tcp_full does not support quick ACKs",
                    ));
                }
                let length = payload
                    .len()
                    .checked_add(FULL_OVERHEAD)
                    .and_then(|value| u32::try_from(value).ok())
                    .ok_or_else(|| PyValueError::new_err("tcp full payload is too large"))?;
                let mut header = [0_u8; 8];
                header[..4].copy_from_slice(&length.to_le_bytes());
                let sequence = self.next_sequence.fetch_add(1, Ordering::Relaxed);
                header[4..].copy_from_slice(&sequence.to_le_bytes());
                let mut checksum = crc32fast::Hasher::new();
                checksum.update(&header);
                checksum.update(payload);
                finish(&header, &checksum.finalize().to_le_bytes())
            }
        }
    }

    /// Exercise the production Python output path in native round-trip tests
    #[cfg(test)]
    fn encode_packet(&self, payload: &[u8], quick_ack: bool) -> PyResult<Vec<u8>> {
        Python::initialize();
        Python::attach(|py| {
            self.encode_bytes(py, payload, quick_ack)
                .map(|frame| frame.as_bytes().to_vec())
        })
    }
}

impl FramePump {
    /// Read complete frames directly from the input, copying only an unfinished frame across calls
    ///
    /// # Arguments
    ///
    /// - `T`: Owned representation of one event returned to the caller.
    /// - `data`: Newly received TCP bytes.
    /// - `convert`: Materializes the caller's event before its underlying bytes are released.
    fn feed<T>(
        &mut self,
        mut data: &[u8],
        mut convert: impl FnMut(FrameEvent<&[u8]>) -> PyResult<T>,
    ) -> PyResult<Vec<T>> {
        let mut events = Vec::new();
        while !data.is_empty() {
            let frame = if self.buffer.is_empty() {
                data
            } else {
                // Stop at the next header or body boundary so following frames stay in the original input
                let take = data.len().min(self.required - self.buffer.len());
                self.append(&data[..take])?;
                data = &data[take..];
                if self.buffer.len() < self.required {
                    break;
                }
                &self.buffer
            };

            match self.parse_one(frame)? {
                Parsed::Incomplete(required) => {
                    self.required = required;
                    if self.buffer.is_empty() {
                        self.append(data)?;
                        break;
                    }
                }
                Parsed::Complete(event, consumed) => {
                    events.push(convert(event)?);
                    if self.mode == TransportMode::Full {
                        self.next_sequence = self.next_sequence.wrapping_add(1);
                    }
                    if self.buffer.is_empty() {
                        data = &data[consumed..];
                    } else {
                        debug_assert_eq!(consumed, self.buffer.len());
                        if self.buffer.capacity() > RETAINED_BUFFER_LIMIT {
                            self.buffer = Vec::new();
                        } else {
                            self.buffer.clear();
                        }
                    }
                }
            }
        }
        Ok(events)
    }

    /// Append only bytes already received, avoiding allocations based solely on a declared payload length
    ///
    /// # Arguments
    ///
    /// - `fragment`: Received part of the one incomplete frame retained across calls.
    fn append(&mut self, fragment: &[u8]) -> PyResult<()> {
        let capacity = self.buffer.capacity();
        if fragment.len() > capacity - self.buffer.len() {
            // Once over half the frame has arrived, cap the last growth at its validated boundary
            let reserve = if capacity > self.required / 2 {
                self.buffer
                    .try_reserve_exact(self.required - self.buffer.len())
            } else {
                self.buffer.try_reserve(fragment.len())
            };
            reserve
                .map_err(|_| PyValueError::new_err("failed to allocate transport frame buffer"))?;
        }
        self.buffer.extend_from_slice(fragment);
        Ok(())
    }

    /// Materialize owned events for native tests using the same parser as the Python entry points
    #[cfg(test)]
    fn feed_data(&mut self, data: &[u8]) -> PyResult<Vec<FrameEvent<Vec<u8>>>> {
        self.feed(data, |event| {
            Ok(match event {
                FrameEvent::Payload {
                    payload,
                    quick_ack_requested,
                } => FrameEvent::Payload {
                    payload: payload.to_vec(),
                    quick_ack_requested,
                },
                FrameEvent::QuickAck(token) => FrameEvent::QuickAck(token),
                FrameEvent::TransportError(code) => FrameEvent::TransportError(code),
            })
        })
    }

    /// Inspect input starting at a frame boundary without advancing the TCP sequence number
    ///
    /// # Arguments
    ///
    /// - `data`: Nonempty slice beginning with a transport header.
    fn parse_one<'a>(&self, data: &'a [u8]) -> PyResult<Parsed<'a>> {
        match self.mode {
            TransportMode::Abridged => self.parse_abridged(data),
            TransportMode::Intermediate => self.parse_intermediate(data, false),
            TransportMode::PaddedIntermediate => self.parse_intermediate(data, true),
            TransportMode::Full => self.parse_full(data),
        }
    }

    /// Parse the compact or extended word count, including client-side quick ACKs
    ///
    /// # Arguments
    ///
    /// - `data`: Nonempty bytes beginning with an abridged length marker or acknowledgement.
    fn parse_abridged<'a>(&self, data: &'a [u8]) -> PyResult<Parsed<'a>> {
        let first = data[0];
        let quick_ack_requested = first & 0x80 != 0;
        if quick_ack_requested && !self.server_side {
            let Some(token) = data.first_chunk::<4>() else {
                return Ok(Parsed::Incomplete(4));
            };
            return Ok(Parsed::Complete(
                FrameEvent::QuickAck(u32::from_be_bytes(*token)),
                4,
            ));
        }
        let marker = first & 0x7f;
        let (header_length, payload_length) = if marker < ABRIDGED_LONG_MARKER {
            (1, usize::from(marker) * 4)
        } else {
            let Some(&[_, a, b, c]) = data.first_chunk::<4>() else {
                return Ok(Parsed::Incomplete(4));
            };
            let words = u32::from_le_bytes([a, b, c, 0]);
            if words < u32::from(ABRIDGED_LONG_MARKER) {
                return Err(PyValueError::new_err("noncanonical tcp abridged length"));
            }
            (4, (words as usize) * 4)
        };
        self.validate_frame_length(payload_length, false)?;
        let frame_length = header_length + payload_length;
        if data.len() < frame_length {
            return Ok(Parsed::Incomplete(frame_length));
        }
        let event = self.payload_event(
            &data[header_length..frame_length],
            false,
            quick_ack_requested,
        )?;
        Ok(Parsed::Complete(event, frame_length))
    }

    /// Verify length and sequence as soon as available, then CRC32 before delivering the full payload
    ///
    /// # Arguments
    ///
    /// - `data`: Input beginning with a full frame's total-length field.
    fn parse_full<'a>(&self, data: &'a [u8]) -> PyResult<Parsed<'a>> {
        let Some(length) = data.first_chunk::<4>() else {
            return Ok(Parsed::Incomplete(4));
        };
        let length = u32::from_le_bytes(*length) as usize;
        self.validate_frame_length(length.saturating_sub(FULL_OVERHEAD), false)?;
        let Some(sequence) = data[4..].first_chunk::<4>() else {
            return Ok(Parsed::Incomplete(8));
        };
        if u32::from_le_bytes(*sequence) != self.next_sequence {
            return Err(PyValueError::new_err("invalid tcp full sequence number"));
        }
        if data.len() < length {
            return Ok(Parsed::Incomplete(length));
        }
        let contents = &data[..length - 4];
        let checksum = u32::from_le_bytes(to_fixed(&data[length - 4..length])?);
        if crc32fast::hash(contents) != checksum {
            return Err(PyValueError::new_err("invalid tcp full CRC32"));
        }
        Ok(Parsed::Complete(
            self.payload_event(&contents[8..], false, false)?,
            length,
        ))
    }

    /// Decode intermediate framing with optional transport padding and quick-ACK request flags
    ///
    /// # Arguments
    ///
    /// - `data`: Bytes beginning with the intermediate length word or acknowledgement.
    /// - `padded`: Whether to allow and remove random transport padding.
    fn parse_intermediate<'a>(&self, data: &'a [u8], padded: bool) -> PyResult<Parsed<'a>> {
        let Some(header) = data.first_chunk::<4>() else {
            return Ok(Parsed::Incomplete(4));
        };
        let raw_length = u32::from_le_bytes(*header);
        let has_quick_ack_bit = raw_length & QUICK_ACK_MASK != 0;
        if has_quick_ack_bit && !self.server_side {
            if padded {
                return Err(PyValueError::new_err(
                    "tcp padded intermediate server frame has the quick-ACK request bit set",
                ));
            }
            return Ok(Parsed::Complete(FrameEvent::QuickAck(raw_length), 4));
        }
        let payload_length = (raw_length & !QUICK_ACK_MASK) as usize;
        self.validate_frame_length(payload_length, padded)?;
        let frame_length = 4 + payload_length;
        if data.len() < frame_length {
            return Ok(Parsed::Incomplete(frame_length));
        }
        let event = self.payload_event(&data[4..frame_length], padded, has_quick_ack_bit)?;
        Ok(Parsed::Complete(event, frame_length))
    }

    /// Converts a complete raw transport payload to an application, ACK or error event.
    ///
    /// Removes padded-intermediate suffix bytes using the plain body length or encrypted block alignment. Invalid shape or excess payload length returns `ValueError`. Random padding byte values are unrestricted.
    ///
    /// # Arguments
    ///
    /// - `payload`: Complete raw payload after its transport frame prefix.
    /// - `padded`: Whether to classify and remove padded-intermediate suffix bytes.
    /// - `quick_ack_requested`: Whether the inbound frame header requested a quick ACK.
    fn payload_event<'a>(
        &self,
        mut payload: &'a [u8],
        padded: bool,
        quick_ack_requested: bool,
    ) -> PyResult<FrameEvent<&'a [u8]>> {
        if padded {
            if (4..=4 + MAX_TRANSPORT_PADDING).contains(&payload.len()) {
                if payload.starts_with(&PADDED_QUICK_ACK_MARKER) {
                    if self.server_side
                        || !(8..=16).contains(&payload.len())
                        || payload[7] & 0x80 == 0
                    {
                        return Err(PyValueError::new_err(
                            "invalid padded intermediate quick ACK",
                        ));
                    }
                    let token = u32::from_le_bytes(to_fixed::<4>(&payload[4..8])?);
                    return Ok(FrameEvent::QuickAck(token));
                }
                let code = i32::from_le_bytes(to_fixed::<4>(&payload[..4])?);
                if code < 0 {
                    return Ok(FrameEvent::TransportError(code));
                }
            }
            let packet_length = padded_packet_length(payload)?;
            // Plain handshake replies may include extra filler before the transport suffix
            if packet_length > self.max_payload_size {
                return Err(PyValueError::new_err(
                    "transport payload exceeds configured maximum",
                ));
            }
            payload = &payload[..packet_length];
        } else if payload.len() == 4 {
            let code = i32::from_le_bytes(to_fixed::<4>(payload)?);
            if code < 0 {
                return Ok(FrameEvent::TransportError(code));
            }
        }
        Ok(FrameEvent::Payload {
            payload,
            quick_ack_requested,
        })
    }

    /// Validates a declared frame payload length against this pump's configured maximum.
    ///
    /// Adds the allowed padded-mode suffix and returns `ValueError` on overflow or excess.
    ///
    /// # Arguments
    ///
    /// - `payload_length`: Declared transport payload size in bytes.
    /// - `padded`: Whether the frame may include up to `MAX_TRANSPORT_PADDING` bytes.
    fn validate_frame_length(&self, payload_length: usize, padded: bool) -> PyResult<()> {
        let maximum = self
            .max_payload_size
            .checked_add(if padded { MAX_TRANSPORT_PADDING } else { 0 })
            .ok_or_else(|| PyValueError::new_err("transport maximum frame length overflow"))?;
        if payload_length > maximum {
            return Err(PyValueError::new_err(
                "transport frame length exceeds configured maximum",
            ));
        }
        if payload_length < 4 || (!padded && !payload_length.is_multiple_of(4)) {
            return Err(PyValueError::new_err("invalid transport frame length"));
        }
        Ok(())
    }
}

/// Determines the embedded MTProto packet length within a padded-intermediate payload.
///
/// Returns `ValueError` for malformed unencrypted or encrypted packet shapes; it deliberately
/// does not treat arbitrary encrypted payload bytes as transport error indicators.
///
/// # Arguments
///
/// - `payload`: Padded-intermediate contents containing an embedded MTProto packet and suffix.
fn padded_packet_length(payload: &[u8]) -> PyResult<usize> {
    if payload.len() >= 20 && payload[..8] == [0; 8] {
        let body_length = i32::from_le_bytes(to_fixed::<4>(&payload[16..20])?);
        if body_length < 0 || body_length % 4 != 0 {
            return Err(PyValueError::new_err(
                "invalid unencrypted MTProto payload in padded intermediate frame",
            ));
        }
        let packet_length = 20_usize
            .checked_add(body_length as usize)
            .ok_or_else(|| PyValueError::new_err("unencrypted MTProto packet length overflow"))?;
        if packet_length > payload.len() {
            return Err(PyValueError::new_err(
                "invalid unencrypted MTProto payload in padded intermediate frame",
            ));
        }
        Ok(packet_length)
    } else {
        let remainder = payload.len().saturating_sub(8) % 16;
        let packet_length = payload.len().saturating_sub(remainder);
        if packet_length < 40 {
            return Err(PyValueError::new_err(
                "invalid encrypted MTProto payload in padded intermediate frame",
            ));
        }
        Ok(packet_length)
    }
}

/// Converts a slice to an exact fixed-width array for frame header decoding.
///
/// Returns `ValueError` rather than panicking on an unexpected length.
///
/// # Arguments
///
/// - `N`: Compile-time width required by the caller.
/// - `data`: Slice expected to contain exactly `N` bytes.
fn to_fixed<const N: usize>(data: &[u8]) -> PyResult<[u8; N]> {
    data.try_into()
        .map_err(|_| PyValueError::new_err("transport frame ended unexpectedly"))
}

/// Unit tests for TCP transport framing, fragmentation and quick-ACK interpretation.
#[cfg(test)]
mod tests {
    use super::*;

    /// Four-byte-aligned payload fixture shared by framing tests.
    const PAYLOAD: [u8; 40] = *b"0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcd";

    #[test]
    /// Verifies fragmentation and coalescing behavior in every native TCP framing mode.
    fn all_modes_roundtrip_fragmented_and_coalesced_frames() {
        for mode in [
            TransportMode::Abridged,
            TransportMode::Intermediate,
            TransportMode::PaddedIntermediate,
            TransportMode::Full,
        ] {
            let encoder = FrameEncoder::new(mode, 1024);
            let encoded = encoder.encode_packet(&PAYLOAD, false).unwrap();
            for split in 0..=encoded.len() {
                let mut decoder = FramePump::new(mode, 1024, false).unwrap();
                let mut events = decoder.feed_data(&encoded[..split]).unwrap();
                events.extend(decoder.feed_data(&encoded[split..]).unwrap());
                assert_eq!(
                    events,
                    vec![FrameEvent::Payload {
                        payload: PAYLOAD.to_vec(),
                        quick_ack_requested: false,
                    }]
                );
            }
            let mut decoder = FramePump::new(mode, 1024, false).unwrap();
            let second_payload: Vec<u8> = (60..116).collect();
            let second_encoded = encoder.encode_packet(&second_payload, false).unwrap();
            let coalesced = [encoded.as_slice(), second_encoded.as_slice()].concat();
            assert_eq!(
                decoder.feed_data(&coalesced).unwrap(),
                vec![
                    FrameEvent::Payload {
                        payload: PAYLOAD.to_vec(),
                        quick_ack_requested: false,
                    },
                    FrameEvent::Payload {
                        payload: second_payload,
                        quick_ack_requested: false,
                    },
                ]
            );
        }
    }

    #[test]
    /// Verifies server-side decoders preserve quick-ACK requests as payload metadata.
    fn server_side_decodes_quick_ack_request_bits() {
        for mode in [
            TransportMode::Abridged,
            TransportMode::Intermediate,
            TransportMode::PaddedIntermediate,
        ] {
            let encoder = FrameEncoder::new(mode, 1024);
            let encoded = encoder.encode_packet(&PAYLOAD, true).unwrap();
            let mut decoder = FramePump::new(mode, 1024, true).unwrap();
            assert_eq!(
                decoder.feed_data(&encoded).unwrap(),
                vec![FrameEvent::Payload {
                    payload: PAYLOAD.to_vec(),
                    quick_ack_requested: true,
                }]
            );
        }
    }

    #[test]
    /// Verifies client-side decoders recognize each published quick-ACK wire representation.
    fn client_side_decodes_all_quick_ack_wire_forms() {
        let token = 0x9234_5678_u32;
        let cases = [
            (TransportMode::Abridged, token.to_be_bytes().to_vec()),
            (TransportMode::Intermediate, token.to_le_bytes().to_vec()),
            (
                TransportMode::PaddedIntermediate,
                [
                    11_u32.to_le_bytes().as_slice(),
                    PADDED_QUICK_ACK_MARKER.as_slice(),
                    token.to_le_bytes().as_slice(),
                    b"pad",
                ]
                .concat(),
            ),
        ];
        for (mode, encoded) in cases {
            let mut decoder = FramePump::new(mode, 1024, false).unwrap();
            assert_eq!(
                decoder.feed_data(&encoded).unwrap(),
                vec![FrameEvent::QuickAck(token)]
            );
        }
    }

    #[test]
    /// Prevents abridged parsing from mistaking encrypted payload bytes for transport errors.
    fn abridged_does_not_peek_for_errors_inside_payload() {
        let mut payload = PAYLOAD;
        payload[..4].copy_from_slice(&(-429_i32).to_le_bytes());
        let encoder = FrameEncoder::new(TransportMode::Abridged, 1024);
        let encoded = encoder.encode_packet(&payload, false).unwrap();
        let mut decoder = FramePump::new(TransportMode::Abridged, 1024, false).unwrap();
        assert_eq!(
            decoder.feed_data(&encoded).unwrap(),
            vec![FrameEvent::Payload {
                payload: payload.to_vec(),
                quick_ack_requested: false,
            }]
        );
    }

    #[test]
    /// Full transport counters wrap independently at the end of the unsigned 32-bit wire range
    fn full_sequence_wraps_in_both_directions() {
        let encoder = FrameEncoder::new(TransportMode::Full, 4);
        encoder.next_sequence.store(u32::MAX, Ordering::Relaxed);
        let mut decoder = FramePump::new(TransportMode::Full, 4, false).unwrap();
        decoder.next_sequence = u32::MAX;
        for sequence in [u32::MAX, 0] {
            let frame = encoder.encode_packet(b"ping", false).unwrap();
            assert_eq!(frame[4..8], sequence.to_le_bytes());
            assert_eq!(
                decoder.feed_data(&frame).unwrap(),
                vec![FrameEvent::Payload {
                    payload: b"ping".to_vec(),
                    quick_ack_requested: false,
                }]
            );
        }
        assert_eq!(decoder.next_sequence, 1);
    }

    #[test]
    /// Ensures declared oversized frame length fails before payload accumulation.
    fn rejects_oversized_frame_at_header() {
        Python::initialize();
        let mut decoder = FramePump::new(TransportMode::Intermediate, 4, false).unwrap();
        let error = decoder.feed_data(&8_u32.to_le_bytes()).unwrap_err();
        assert!(error.to_string().contains("exceeds configured maximum"));
    }

    #[test]
    /// Completing a fragmented packet must not buffer a following coalesced burst
    fn buffers_only_the_unfinished_frame() {
        let payload = vec![7; 512 * 1024];
        let encoder = FrameEncoder::new(TransportMode::Intermediate, payload.len());
        let encoded = encoder.encode_packet(&payload, false).unwrap();
        let mut decoder =
            FramePump::new(TransportMode::Intermediate, payload.len(), false).unwrap();
        assert_eq!(decoder.feed_data(&encoded).unwrap().len(), 1);
        assert_eq!(decoder.buffer.capacity(), 0);
        let short = encoder.encode_packet(b"ping", false).unwrap();
        assert!(decoder.feed_data(&short[..1]).unwrap().is_empty());
        let burst = [&short[1..], encoded.as_slice(), &short[..3]].concat();
        assert_eq!(decoder.feed_data(&burst).unwrap().len(), 2);
        assert_eq!(decoder.buffer, &short[..3]);
        assert!(decoder.buffer.capacity() < payload.len());
        assert_eq!(decoder.feed_data(&short[3..]).unwrap().len(), 1);
    }

    #[test]
    /// Release a large incomplete frame's allocation as soon as the last byte arrives
    fn releases_oversized_receive_buffer_after_drain() {
        let payload = vec![7; RETAINED_BUFFER_LIMIT + 16];
        let encoder = FrameEncoder::new(TransportMode::Intermediate, payload.len());
        let encoded = encoder.encode_packet(&payload, false).unwrap();
        let mut decoder =
            FramePump::new(TransportMode::Intermediate, payload.len(), false).unwrap();
        let split = encoded.len() - 1;
        assert!(decoder.feed_data(&encoded[..split]).unwrap().is_empty());
        assert!(decoder.buffer.capacity() > RETAINED_BUFFER_LIMIT);
        let events = decoder.feed_data(&encoded[split..]).unwrap();
        assert_eq!(events.len(), 1);
        assert!(decoder.buffer.is_empty());
        assert_eq!(decoder.buffer.capacity(), 0);
    }
}
