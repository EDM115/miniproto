# miniproto_native::tl

Source: https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/

## Provenance

- Rust visibility: `crate`
- Source: [`rust/miniproto/src/tl.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/tl.rs#L1)
- Python exposure: Not evidenced by static PyO3 attributes.

## Documented items

- [`miniproto_native::tl::register()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/register.md)
- [`miniproto_native::tl::tl_decode_bytes()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-decode-bytes.md)
- [`miniproto_native::tl::tl_decode_double()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-decode-double.md)
- [`miniproto_native::tl::tl_decode_int()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-decode-int.md)
- [`miniproto_native::tl::tl_decode_int128()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-decode-int128.md)
- [`miniproto_native::tl::tl_decode_int256()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-decode-int256.md)
- [`miniproto_native::tl::tl_decode_int_vector()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-decode-int-vector.md)
- [`miniproto_native::tl::tl_decode_long()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-decode-long.md)
- [`miniproto_native::tl::tl_decode_long_vector()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-decode-long-vector.md)
- [`miniproto_native::tl::tl_decode_string()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-decode-string.md)
- [`miniproto_native::tl::tl_decode_uint()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-decode-uint.md)
- [`miniproto_native::tl::tl_encode_bytes()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-encode-bytes.md)
- [`miniproto_native::tl::tl_encode_double()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-encode-double.md)
- [`miniproto_native::tl::tl_encode_int()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-encode-int.md)
- [`miniproto_native::tl::tl_encode_int128()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-encode-int128.md)
- [`miniproto_native::tl::tl_encode_int256()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-encode-int256.md)
- [`miniproto_native::tl::tl_encode_int_vector()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-encode-int-vector.md)
- [`miniproto_native::tl::tl_encode_long()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-encode-long.md)
- [`miniproto_native::tl::tl_encode_long_vector()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-encode-long-vector.md)
- [`miniproto_native::tl::tl_encode_string()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-encode-string.md)
- [`miniproto_native::tl::tl_encode_uint()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-encode-uint.md)
- [`miniproto_native::tl::tl_fast_decode()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-fast-decode.md)
- [`miniproto_native::tl::tl_fast_decode_record()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-fast-decode-record.md)
- [`miniproto_native::tl::tl_fast_encode()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-fast-encode.md)

*miniproto_native / [tl](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl.md)*

---

Registers primitive and generated fast-path TL codec callables.
Native primitive and generated fast-path codecs for Telegram's Type Language (TL).

Primitive `tl_*` exports share the Python fallback's calling conventions. Optional `tl_fast_encode`, `tl_fast_decode` and `tl_fast_decode_record` exports return `None` when the constructor has no matching fast path. Malformed wire data raises `ValueError`, checked allocation failures raise `MemoryError`, and PyO3 conversion errors propagate unchanged. Large primitive-vector operations detach from Python.
`generated_tl.rs` supplies trusted metadata. Some descriptor indices and bit positions rely on generator invariants instead of per-call validation.

## Structs

### `FastConstructorSpec`

```rust
struct FastConstructorSpec {
    constructor_id: u32,
    name: &'static str,
    encode: bool,
    decode: bool,
    value_count: usize,
    fields: &'static [FastFieldSpec],
}
```

*Defined in `rust/miniproto/src/tl.rs:87-100`*

Generated metadata for one selected TL constructor fast path.

#### Fields

- **`constructor_id`**: `u32`

  Constructor id serialized for boxed values.

- **`name`**: `&'static str`

  Generated schema name used in validation errors.

- **`encode`**: `bool`

  Whether this constructor has a native encoder.

- **`decode`**: `bool`

  Whether this constructor has a native decoder.

- **`value_count`**: `usize`

  Exact number of Python tuple values expected by the fast path.

- **`fields`**: `&'static [FastFieldSpec]`

  Ordered generated field descriptors.

#### Trait Implementations

##### `impl Same for FastConstructorSpec`

- <span id="fastconstructorspec-same-type-output"></span>`type Output = T`

##### `impl Ungil for FastConstructorSpec`

## Enums

### `FastWireType`

```rust
enum FastWireType {
    Int,
    Long,
    UInt64,
    Bytes,
    String,
    VectorLong,
    Object,
    EmptyObject,
    Raw,
    MessageContainer,
}
```

*Defined in `rust/miniproto/src/tl.rs:37-58`*

Wire representation supported by the generated fast-constructor codec.

#### Variants

- **`Int`**

  Signed 32-bit little-endian integer.

- **`Long`**

  Signed 64-bit little-endian integer.

- **`UInt64`**

  Unsigned 64-bit little-endian integer.

- **`Bytes`**

  TL length-prefixed bytes.

- **`String`**

  UTF-8 TL length-prefixed bytes.

- **`VectorLong`**

  A generic TL vector of signed 64-bit integers.

- **`Object`**

  A generated object field supported only while encoding.

- **`EmptyObject`**

  A constructor id represented by an otherwise fieldless object.

- **`Raw`**

  The complete remaining wire suffix.

- **`MessageContainer`**

  MTProto's message-container sequence.

#### Trait Implementations

##### `impl Clone for FastWireType`

- <span id="fastwiretype-clone"></span>`fn clone(&self) -> Self`

##### `impl Copy for FastWireType`

##### `impl Same for FastWireType`

- <span id="fastwiretype-same-type-output"></span>`type Output = T`

##### `impl Ungil for FastWireType`

### `FastFieldSpec`

```rust
enum FastFieldSpec {
    Flags {
        group: usize,
    },
    True {
        value: usize,
        group: usize,
        bit: u32,
    },
    Value {
        value: usize,
        wire_type: FastWireType,
    },
}
```

*Defined in `rust/miniproto/src/tl.rs:62-84`*

One generated field action used to encode or decode a fast TL constructor.

#### Variants

- **`Flags`**

  Reads or writes one flags word in the specified flags group.

- **`True`**

  Maps a generated boolean value to one bit in a flags word.

- **`Value`**

  Maps a Python tuple value to a non-flag wire representation.

#### Trait Implementations

##### `impl Clone for FastFieldSpec`

- <span id="fastfieldspec-clone"></span>`fn clone(&self) -> Self`

##### `impl Copy for FastFieldSpec`

##### `impl Same for FastFieldSpec`

- <span id="fastfieldspec-same-type-output"></span>`type Output = T`

##### `impl Ungil for FastFieldSpec`

## Functions

### `register()`

```rust
fn register(m: &Bound<'_, pyo3::types::PyModule>) -> PyResult<()>
```

*Defined in `rust/miniproto/src/tl.rs:109-134`*

Registers the fallback-compatible `tl_*` Python functions on `miniproto._native`.

Returns a PyO3 error if any function cannot be exported.

#### Arguments

- `m`: The Python extension module receiving the TL callables.

### `tl_fast_encode()`

```rust
fn tl_fast_encode<'py>(constructor_id: u32, values: &Bound<'py, pyo3::types::PyTuple>, boxed: bool) -> PyResult<Option<Bound<'py, pyo3::types::PyBytes>>>
```

*Defined in `rust/miniproto/src/tl.rs:151-217`*

Attempts Python `tl_fast_encode` for a generated constructor.

`values` must have the generated constructor's exact tuple arity; `boxed` controls whether the
constructor id is emitted. Returns `None` if no native encoder exists, encoded bytes on
success or a Python exception for incompatible values or generated metadata. PyO3 conversion
failures from tuple lookup/extraction propagate as `TypeError`, `OverflowError` or the source
Python exception; algorithm and descriptor validation failures intentionally use `ValueError`.

#### Arguments

- `constructor_id`: Generated TL constructor id selecting a trusted fast-path descriptor.
- `values`: Python tuple whose exact arity and value types must match that descriptor.
- `boxed`: Whether to serialize the constructor id before its fields.

### `__pyfunction_tl_fast_encode`

```rust
unsafe fn __pyfunction_tl_fast_encode<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/tl.rs:149`*

### `tl_fast_decode()`

```rust
fn tl_fast_decode(py: Python<'_>, constructor_id: u32, data: &[u8], offset: i128, boxed: bool) -> PyResult<Option<(Py<pyo3::types::PyTuple>, usize)>>
```

*Defined in `rust/miniproto/src/tl.rs:236-258`*

Attempts Python `tl_fast_decode` for a generated constructor at `offset`.

`boxed` requires and verifies the constructor id. Returns `None` if no native decoder exists,
otherwise `(values_tuple, next_offset)`; malformed wire input raises a Python exception. This
conversion necessarily holds the GIL to create Python objects. PyO3 conversion errors are
propagated unchanged, whereas malformed TL bytes use `ValueError`. Descriptor indices and flag
bits come from trusted generated metadata and are not revalidated on every hot-path call.

#### Arguments

- `py`: The acquired GIL token used to construct decoded Python values.
- `constructor_id`: Generated TL constructor id selecting a trusted fast-path descriptor.
- `data`: TL wire bytes to decode.
- `offset`: Byte offset at which this constructor begins.
- `boxed`: Whether `data` starts with and must match the constructor id.

### `__pyfunction_tl_fast_decode`

```rust
unsafe fn __pyfunction_tl_fast_decode<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/tl.rs:234`*

### `tl_fast_decode_record()`

```rust
fn tl_fast_decode_record<'py>(constructor_id: u32, data: &[u8], slots: &Bound<'py, pyo3::types::PyTuple>, new: &Bound<'py, PyAny>, offset: i128, boxed: bool, complete: bool) -> PyResult<Option<Bound<'py, PyAny>>>
```

*Defined in `rust/miniproto/src/tl.rs:276-320`*

Decode a generated record into a fresh object using its prebound frozen slot setters.

Schema-level token conversion stays with the tuple decoder. This entry point accepts only
records whose fields can be assigned directly, without Python-side transformations.

#### Arguments

- `constructor_id`: Reviewed wire identifier of the exact generated class.
- `data`: Immutable TL wire bytes.
- `slots`: Generated owner class and tuple of slot setters in wire order.
- `new`: Python's `object.__new__` for a fresh data instance.
- `offset`: Byte index of the first constructor or field.
- `boxed`: Whether the input contains a constructor identifier.
- `complete`: Reject trailing bytes and return only the instance instead of an instance/offset pair.

### `__pyfunction_tl_fast_decode_record`

```rust
unsafe fn __pyfunction_tl_fast_decode_record<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/tl.rs:274`*

### `decode_fast_fields()`

```rust
fn decode_fast_fields(py: Python<'_>, spec: &FastConstructorSpec, data: &[u8], offset: usize, boxed: bool, store: impl FnMut(usize, Py<PyAny>) -> PyResult<()>) -> PyResult<usize>
```

*Defined in `rust/miniproto/src/tl.rs:332-382`*

Read one wire value and deliver each field to a tuple builder or a generated slot setter.

#### Arguments

- `py`: Attached interpreter token for decoded Python values.
- `spec`: Trusted generated specification of the enclosing constructor.
- `data`: Immutable TL wire data.
- `offset`: Byte index of the first constructor or field.
- `boxed`: Whether to check for a matching constructor first.
- `store`: Stores a decoded Python field at a zero-based value index.

### `validate_message_id_count()`

```rust
fn validate_message_id_count(constructor_id: u32, count: usize) -> PyResult<()>
```

*Defined in `rust/miniproto/src/tl.rs:390-402`*

Check the service message limit without restricting ordinary API vectors

#### Arguments

- `constructor_id`: Wire ID of the service message that owns the vector
- `count`: Number of message identifiers in the vector

### `validate_message_statuses()`

```rust
fn validate_message_statuses(statuses: &[u8]) -> PyResult<()>
```

*Defined in `rust/miniproto/src/tl.rs:409-421`*

Check one status byte per message, allowing the five documented high-bit modifiers

#### Arguments

- `statuses`: Encoded status bytes in the order of the requested messages

### `validate_container_count()`

```rust
fn validate_container_count(count: usize) -> PyResult<()>
```

*Defined in `rust/miniproto/src/tl.rs:428-435`*

Check the number of messages before allocating the container

#### Arguments

- `count`: Declared number of messages in a simple container

### `validate_container_member()`

```rust
fn validate_container_member(seq_no: i32, length: i32) -> PyResult<()>
```

*Defined in `rust/miniproto/src/tl.rs:443-455`*

Check the nonnegative message sequence and a body of at least one whole TL word

#### Arguments

- `seq_no`: Sequence number carried by the inner message
- `length`: Declared byte length of the inner message body

### `encode_fast_value()`

```rust
fn encode_fast_value(output: &mut Vec<u8>, value: &Bound<'_, PyAny>, wire_type: FastWireType, constructor_id: u32) -> PyResult<()>
```

*Defined in `rust/miniproto/src/tl.rs:468-502`*

Appends one generated field value to a fast-path TL output buffer.

Returns a Python exception for incompatible Python values, unrepresentable sizes or an
encode-only generated object mismatch.

#### Arguments

- `output`: Destination buffer receiving the encoded field.
- `value`: Python value to convert according to `wire_type`.
- `wire_type`: Trusted generated representation directive for `value`.
- `constructor_id`: Enclosing constructor for service-specific limits

### `finish_message_container()`

```rust
fn finish_message_container<'py>(prefix: &[u8], value: &Bound<'py, PyAny>) -> PyResult<Bound<'py, pyo3::types::PyBytes>>
```

*Defined in `rust/miniproto/src/tl.rs:510-549`*

Validate message headers, then copy immutable bodies directly to one Python container

#### Arguments

- `prefix`: Already encoded fields, including the constructor for boxed containers.
- `value`: Sequence of message identifier, sequence number and body triples.

### `decode_fast_value()`

```rust
fn decode_fast_value(py: Python<'_>, data: &[u8], cursor: &mut usize, wire_type: FastWireType, constructor_id: u32) -> PyResult<Py<PyAny>>
```

*Defined in `rust/miniproto/src/tl.rs:563-628`*

Decodes one generated field from `data`, advancing `cursor` and creating a Python value.

Returns a Python exception for malformed data or unsupported generated decode types; requires
the GIL through `py` because the result is a Python object.

#### Arguments

- `py`: The acquired GIL token used to create the decoded Python value.
- `data`: Complete TL input buffer.
- `cursor`: Mutable offset advanced past the decoded field.
- `wire_type`: Trusted generated representation directive for the field.
- `constructor_id`: Enclosing constructor for service-specific limits

### `decode_message_container()`

```rust
fn decode_message_container(py: Python<'_>, data: &[u8], cursor: &mut usize) -> PyResult<Py<PyAny>>
```

*Defined in `rust/miniproto/src/tl.rs:640-676`*

Decodes an MTProto message-container field into a Python tuple of `(id, seq_no, body)` tuples.

Advances `cursor` and returns Python exceptions for truncated, negative, oversized, or
unallocatable container contents.

#### Arguments

- `py`: The acquired GIL token used to create the result tuple and bytes objects.
- `data`: Complete TL input buffer containing the container.
- `cursor`: Mutable offset advanced past every decoded member.

### `bytes_layout()`

```rust
fn bytes_layout(length: usize, framed: bool) -> PyResult<([u8; 4], usize, usize)>
```

*Defined in `rust/miniproto/src/tl.rs:684-703`*

Builds the header word, its wire size and the zero-padding length of a byte field

#### Arguments

- `length`: Raw byte count before prefix and padding.
- `framed`: Whether this is a TL byte string or an unframed RPC suffix.

### `finish_bytes_slice()`

```rust
fn finish_bytes_slice<'py>(py: Python<'py>, prefix: &[u8], value: &[u8], framed: bool) -> PyResult<Bound<'py, pyo3::types::PyBytes>>
```

*Defined in `rust/miniproto/src/tl.rs:713-730`*

Writes an immutable field into the final Python bytes without an intermediate payload buffer

#### Arguments

- `py`: Attached interpreter token used to allocate the result.
- `prefix`: Previously encoded fields.
- `value`: Immutable payload to append.
- `framed`: Whether to prefix and pad this field.

### `finish_wire_bytes()`

```rust
fn finish_wire_bytes<'py>(prefix: &[u8], value: &Bound<'py, PyAny>, framed: bool) -> PyResult<Bound<'py, pyo3::types::PyBytes>>
```

*Defined in `rust/miniproto/src/tl.rs:739-772`*

Copies one Python buffer into the final output while keeping mutable exporters pinned

#### Arguments

- `prefix`: Previously encoded fields.
- `value`: Python bytes, bytearray or memoryview in logical order.
- `framed`: Whether to prefix and pad this field.

### `append_tl_bytes()`

```rust
fn append_tl_bytes(output: &mut Vec<u8>, value: &[u8]) -> PyResult<()>
```

*Defined in `rust/miniproto/src/tl.rs:780-789`*

Appends a checked, length-prefixed TL field to a constructor under construction

#### Arguments

- `output`: Destination buffer receiving the encoded TL bytes field.
- `value`: Raw bytes to prefix and pad.

### `wire_bytes()`

```rust
fn wire_bytes<'py>(value: &Bound<'py, PyAny>) -> PyResult<Bound<'py, pyo3::types::PyBytes>>
```

*Defined in `rust/miniproto/src/tl.rs:796-803`*

Borrows immutable Python bytes or snapshots another buffer in logical byte order.

#### Arguments

- `value`: Byte buffer supplied by a scalar or generated TL encoder.

### `decode_tl_bytes_slice()`

```rust
fn decode_tl_bytes_slice(data: &[u8], offset: usize) -> PyResult<(&[u8], usize)>
```

*Defined in `rust/miniproto/src/tl.rs:813-846`*

Borrows one padded TL bytes payload and returns it with its next aligned offset.

Returns `ValueError` for a malformed prefix, truncated payload, missing or nonzero padding, or offset overflow.

#### Arguments

- `data`: Complete TL input buffer.
- `offset`: Byte offset at which the TL bytes length prefix starts.

### `tl_encode_int()`

```rust
fn tl_encode_int(value: i32) -> Vec<u8>
```

*Defined in `rust/miniproto/src/tl.rs:854-856`*

Encodes Python `tl_encode_int(value)` as a four-byte little-endian signed integer.

#### Arguments

- `value`: Signed 32-bit integer to serialize.

### `__pyfunction_tl_encode_int`

```rust
unsafe fn __pyfunction_tl_encode_int<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/tl.rs:853`*

### `tl_decode_int()`

```rust
fn tl_decode_int(data: &[u8], offset: i128) -> PyResult<(i32, usize)>
```

*Defined in `rust/miniproto/src/tl.rs:865-869`*

Decodes Python `tl_decode_int(data, offset)` and returns `(value, next_offset)` or `ValueError`.

#### Arguments

- `data`: TL bytes containing a four-byte signed integer.
- `offset`: Byte offset at which the integer starts.

### `__pyfunction_tl_decode_int`

```rust
unsafe fn __pyfunction_tl_decode_int<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/tl.rs:864`*

### `tl_encode_uint()`

```rust
fn tl_encode_uint(value: u32) -> Vec<u8>
```

*Defined in `rust/miniproto/src/tl.rs:877-879`*

Encodes Python `tl_encode_uint(value)` as a four-byte little-endian unsigned integer.

#### Arguments

- `value`: Unsigned 32-bit integer to serialize.

### `__pyfunction_tl_encode_uint`

```rust
unsafe fn __pyfunction_tl_encode_uint<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/tl.rs:876`*

### `tl_decode_uint()`

```rust
fn tl_decode_uint(data: &[u8], offset: i128) -> PyResult<(u32, usize)>
```

*Defined in `rust/miniproto/src/tl.rs:888-892`*

Decodes Python `tl_decode_uint(data, offset)` and returns `(value, next_offset)` or `ValueError`.

#### Arguments

- `data`: TL bytes containing a four-byte unsigned integer.
- `offset`: Byte offset at which the integer starts.

### `__pyfunction_tl_decode_uint`

```rust
unsafe fn __pyfunction_tl_decode_uint<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/tl.rs:887`*

### `tl_encode_long()`

```rust
fn tl_encode_long(value: i64) -> Vec<u8>
```

*Defined in `rust/miniproto/src/tl.rs:900-902`*

Encodes Python `tl_encode_long(value)` as an eight-byte little-endian signed integer.

#### Arguments

- `value`: Signed 64-bit integer to serialize.

### `__pyfunction_tl_encode_long`

```rust
unsafe fn __pyfunction_tl_encode_long<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/tl.rs:899`*

### `tl_decode_long()`

```rust
fn tl_decode_long(data: &[u8], offset: i128) -> PyResult<(i64, usize)>
```

*Defined in `rust/miniproto/src/tl.rs:911-915`*

Decodes Python `tl_decode_long(data, offset)` and returns `(value, next_offset)` or `ValueError`.

#### Arguments

- `data`: TL bytes containing an eight-byte signed integer.
- `offset`: Byte offset at which the integer starts.

### `__pyfunction_tl_decode_long`

```rust
unsafe fn __pyfunction_tl_decode_long<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/tl.rs:910`*

### `tl_encode_int128()`

```rust
fn tl_encode_int128(value: &Bound<'_, PyAny>) -> PyResult<Vec<u8>>
```

*Defined in `rust/miniproto/src/tl.rs:925-927`*

Encodes Python `tl_encode_int128(value)` to 16 little-endian bytes via `int.to_bytes`.

Python raises if `value` cannot fit the requested unsigned representation.

#### Arguments

- `value`: Python integer to convert to exactly 16 little-endian bytes.

### `__pyfunction_tl_encode_int128`

```rust
unsafe fn __pyfunction_tl_encode_int128<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/tl.rs:924`*

### `tl_decode_int128()`

```rust
fn tl_decode_int128(py: Python<'_>, data: &[u8], offset: i128) -> PyResult<(Py<PyAny>, usize)>
```

*Defined in `rust/miniproto/src/tl.rs:939-943`*

Decodes Python `tl_decode_int128(data, offset)` to a Python integer and next offset.

Returns `ValueError` for truncated input and holds the GIL to construct the Python integer.

#### Arguments

- `py`: The acquired GIL token used to construct the Python integer.
- `data`: TL bytes containing a 16-byte integer field.
- `offset`: Byte offset at which the fixed-width field starts.

### `__pyfunction_tl_decode_int128`

```rust
unsafe fn __pyfunction_tl_decode_int128<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/tl.rs:938`*

### `tl_encode_int256()`

```rust
fn tl_encode_int256(value: &Bound<'_, PyAny>) -> PyResult<Vec<u8>>
```

*Defined in `rust/miniproto/src/tl.rs:953-955`*

Encodes Python `tl_encode_int256(value)` to 32 little-endian bytes via `int.to_bytes`.

Python raises if `value` cannot fit the requested unsigned representation.

#### Arguments

- `value`: Python integer to convert to exactly 32 little-endian bytes.

### `__pyfunction_tl_encode_int256`

```rust
unsafe fn __pyfunction_tl_encode_int256<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/tl.rs:952`*

### `tl_decode_int256()`

```rust
fn tl_decode_int256(py: Python<'_>, data: &[u8], offset: i128) -> PyResult<(Py<PyAny>, usize)>
```

*Defined in `rust/miniproto/src/tl.rs:967-971`*

Decodes Python `tl_decode_int256(data, offset)` to a Python integer and next offset.

Returns `ValueError` for truncated input and holds the GIL to construct the Python integer.

#### Arguments

- `py`: The acquired GIL token used to construct the Python integer.
- `data`: TL bytes containing a 32-byte integer field.
- `offset`: Byte offset at which the fixed-width field starts.

### `__pyfunction_tl_decode_int256`

```rust
unsafe fn __pyfunction_tl_decode_int256<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/tl.rs:966`*

### `tl_encode_double()`

```rust
fn tl_encode_double(value: f64) -> Vec<u8>
```

*Defined in `rust/miniproto/src/tl.rs:979-981`*

Encodes Python `tl_encode_double(value)` as eight IEEE-754 little-endian bytes.

#### Arguments

- `value`: Double-precision value to serialize.

### `__pyfunction_tl_encode_double`

```rust
unsafe fn __pyfunction_tl_encode_double<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/tl.rs:978`*

### `tl_decode_double()`

```rust
fn tl_decode_double(data: &[u8], offset: i128) -> PyResult<(f64, usize)>
```

*Defined in `rust/miniproto/src/tl.rs:990-994`*

Decodes Python `tl_decode_double(data, offset)` and returns `(value, next_offset)` or `ValueError`.

#### Arguments

- `data`: TL bytes containing an eight-byte double.
- `offset`: Byte offset at which the double starts.

### `__pyfunction_tl_decode_double`

```rust
unsafe fn __pyfunction_tl_decode_double<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/tl.rs:989`*

### `tl_encode_bytes()`

```rust
fn tl_encode_bytes<'py>(value: &Bound<'py, PyAny>) -> PyResult<Bound<'py, pyo3::types::PyBytes>>
```

*Defined in `rust/miniproto/src/tl.rs:1002-1004`*

Encodes Python `tl_encode_bytes(value)` with TL's short/long length prefix and zero padding.

#### Arguments

- `value`: Must contain at most `2**24 - 1` bytes.

### `__pyfunction_tl_encode_bytes`

```rust
unsafe fn __pyfunction_tl_encode_bytes<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/tl.rs:1001`*

### `tl_decode_bytes()`

```rust
fn tl_decode_bytes(data: &[u8], offset: i128) -> PyResult<(&[u8], usize)>
```

*Defined in `rust/miniproto/src/tl.rs:1015-1018`*

Decodes Python `tl_decode_bytes(data, offset)` and returns bytes plus the next aligned offset.

Returns `ValueError` for malformed or truncated TL data.

#### Arguments

- `data`: TL bytes containing one length-prefixed byte field.
- `offset`: Byte offset at which the field starts.

### `__pyfunction_tl_decode_bytes`

```rust
unsafe fn __pyfunction_tl_decode_bytes<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/tl.rs:1014`*

### `tl_encode_string()`

```rust
fn tl_encode_string<'py>(py: Python<'py>, value: &str) -> PyResult<Bound<'py, pyo3::types::PyBytes>>
```

*Defined in `rust/miniproto/src/tl.rs:1027-1029`*

Encodes Python `tl_encode_string(value)` as UTF-8 TL bytes.

#### Arguments

- `py`: Attached interpreter token used to allocate the result.
- `value`: Its UTF-8 encoding must contain at most `2**24 - 1` bytes.

### `__pyfunction_tl_encode_string`

```rust
unsafe fn __pyfunction_tl_encode_string<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/tl.rs:1026`*

### `tl_decode_string()`

```rust
fn tl_decode_string(data: &[u8], offset: i128) -> PyResult<(&str, usize)>
```

*Defined in `rust/miniproto/src/tl.rs:1040-1046`*

Decodes Python `tl_decode_string(data, offset)` as UTF-8 and returns it with the next offset.

Returns `ValueError` for malformed TL data or non-UTF-8 payload bytes.

#### Arguments

- `data`: TL bytes containing one length-prefixed string field.
- `offset`: Byte offset at which the field starts.

### `__pyfunction_tl_decode_string`

```rust
unsafe fn __pyfunction_tl_decode_string<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/tl.rs:1039`*

### `extract_integers()`

```rust
fn extract_integers<'py, T: FromPyObjectOwned<'py>>(values: &Bound<'py, PyAny>) -> PyResult<Vec<T>>
```

*Defined in `rust/miniproto/src/tl.rs:1054-1069`*

Converts the public wrapper's immutable tuple without creating a Python iterator or owning each item

#### Arguments

- `T`: Signed integer representation of one element.
- `values`: A materialized tuple or a sequence passed directly to the extension.

### `encode_integer_vector()`

```rust
fn encode_integer_vector<'py, T: FromPyObjectOwned<'py> + Send, const WIDTH: usize>(py: Python<'py>, values: &Bound<'py, PyAny>, to_bytes: fn(T) -> [u8; WIDTH]) -> PyResult<Bound<'py, pyo3::types::PyBytes>>
```

*Defined in `rust/miniproto/src/tl.rs:1081-1118`*

Serializes a tuple directly into Python output, detaching larger vectors after integer extraction

#### Arguments

- `T`: Signed integer representation.
- `WIDTH`: Width of a single encoded integer in bytes.
- `py`: Attached interpreter token used to allocate and detach.
- `values`: A Python sequence of integer values.
- `to_bytes`: Conversion to the element's little-endian wire bytes.

### `tl_encode_int_vector()`

```rust
fn tl_encode_int_vector<'py>(py: Python<'py>, values: &Bound<'py, PyAny>) -> PyResult<Bound<'py, pyo3::types::PyBytes>>
```

*Defined in `rust/miniproto/src/tl.rs:1129-1134`*

Encodes Python `tl_encode_int_vector(values)` as a generic TL vector of 32-bit integers.

Large vector encoding releases the GIL; invalid size or allocation raises a Python exception.

#### Arguments

- `py`: The acquired GIL token used to detach large vector encoding.
- `values`: Signed 32-bit values to serialize.

### `__pyfunction_tl_encode_int_vector`

```rust
unsafe fn __pyfunction_tl_encode_int_vector<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/tl.rs:1128`*

### `tl_decode_int_vector()`

```rust
fn tl_decode_int_vector(py: Python<'_>, data: &Bound<'_, PyAny>, offset: i128) -> PyResult<(Py<pyo3::types::PyTuple>, usize)>
```

*Defined in `rust/miniproto/src/tl.rs:1147-1164`*

Decodes Python `tl_decode_int_vector(data, offset)` into values and a next offset.

The signed Python offset must fit `usize`; large decoding releases the GIL and malformed input
returns a Python exception.

#### Arguments

- `py`: The acquired GIL token used to detach large vector decoding.
- `data`: TL bytes containing a generic integer vector.
- `offset`: Python-facing signed byte offset that must convert to `usize`.

### `__pyfunction_tl_decode_int_vector`

```rust
unsafe fn __pyfunction_tl_decode_int_vector<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/tl.rs:1146`*

### `tl_encode_long_vector()`

```rust
fn tl_encode_long_vector<'py>(py: Python<'py>, values: &Bound<'py, PyAny>) -> PyResult<Bound<'py, pyo3::types::PyBytes>>
```

*Defined in `rust/miniproto/src/tl.rs:1175-1180`*

Encodes Python `tl_encode_long_vector(values)` as a generic TL vector of 64-bit integers.

Large vector encoding releases the GIL; invalid size or allocation raises a Python exception.

#### Arguments

- `py`: The acquired GIL token used to detach large vector encoding.
- `values`: Signed 64-bit values to serialize.

### `__pyfunction_tl_encode_long_vector`

```rust
unsafe fn __pyfunction_tl_encode_long_vector<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/tl.rs:1174`*

### `tl_decode_long_vector()`

```rust
fn tl_decode_long_vector(py: Python<'_>, data: &Bound<'_, PyAny>, offset: i128) -> PyResult<(Py<pyo3::types::PyTuple>, usize)>
```

*Defined in `rust/miniproto/src/tl.rs:1193-1210`*

Decodes Python `tl_decode_long_vector(data, offset)` into values and a next offset.

The signed Python offset must fit `usize`; large decoding releases the GIL and malformed input
returns a Python exception.

#### Arguments

- `py`: The acquired GIL token used to detach large vector decoding.
- `data`: TL bytes containing a generic long vector.
- `offset`: Python-facing signed byte offset that must convert to `usize`.

### `__pyfunction_tl_decode_long_vector`

```rust
unsafe fn __pyfunction_tl_decode_long_vector<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/tl.rs:1192`*

### `with_vector_payload()`

```rust
fn with_vector_payload(data: &Bound<'_, PyAny>, offset: usize, width: usize, decode: impl FnOnce(&[u8]) -> PyResult<Py<pyo3::types::PyTuple>>) -> PyResult<(Py<pyo3::types::PyTuple>, usize)>
```

*Defined in `rust/miniproto/src/tl.rs:1220-1268`*

Borrow immutable input or snapshot only the bounded field of an exported buffer

#### Arguments

- `data`: Python wire buffer or a compatibility sequence of byte values.
- `offset`: Offset of the boxed vector within the input.
- `width`: Number of bytes per element.
- `decode`: Converts a validated immutable payload to its Python result.

### `read_slice()`

```rust
fn read_slice(data: &[u8], offset: usize, length: usize) -> PyResult<&[u8]>
```

*Defined in `rust/miniproto/src/tl.rs:1279-1284`*

Borrows `length` bytes at `offset` from a TL buffer.

Returns `ValueError` rather than panicking if the requested range is not present.

#### Arguments

- `data`: Complete TL input buffer.
- `offset`: Byte offset at which the requested range begins.
- `length`: Number of bytes to borrow.

### `read_fixed()`

```rust
fn read_fixed<const N: usize>(data: &[u8], offset: usize) -> PyResult<[u8; N]>
```

*Defined in `rust/miniproto/src/tl.rs:1296-1298`*

Reads an exactly `N`-byte TL field at `offset`.

Returns `ValueError` for a truncated buffer; its `expect` is safe after `read_slice` verified
the length.

#### Arguments

- `N`: Compile-time fixed width required by the caller.
- `data`: Complete TL input buffer.
- `offset`: Byte offset at which the fixed-width field begins.

### `py_int_to_le_bytes()`

```rust
fn py_int_to_le_bytes(value: &Bound<'_, PyAny>, width: usize) -> PyResult<Vec<u8>>
```

*Defined in `rust/miniproto/src/tl.rs:1308-1316`*

Calls Python `int.to_bytes(width, "little")` for fixed-width unsigned TL integer fields.

Propagates Python conversion exceptions and returns `ValueError` for an unexpected width.

#### Arguments

- `value`: Python integer exposing `to_bytes`.
- `width`: Required serialized width in bytes.

### `py_int_from_le_bytes()`

```rust
fn py_int_from_le_bytes(py: Python<'_>, bytes: &[u8]) -> PyResult<Py<PyAny>>
```

*Defined in `rust/miniproto/src/tl.rs:1326-1332`*

Calls Python `int.from_bytes(bytes, "little")` while holding the supplied GIL token.

Returns any exception raised while importing or invoking Python builtins.

#### Arguments

- `py`: The acquired GIL token used to import and invoke Python builtins.
- `bytes`: Little-endian bytes to pass to `int.from_bytes`.

### `decode_i32_vector_payload()`

```rust
fn decode_i32_vector_payload(payload: &[u8]) -> PyResult<Vec<i32>>
```

*Defined in `rust/miniproto/src/tl.rs:1374-1389`*

Decodes the validated payload of a signed 32-bit vector without copying its input

#### Arguments

- `payload`: Validated vector element bytes with a length divisible by four

### `append_i64_vector()`

```rust
fn append_i64_vector(output: &mut Vec<u8>, values: &[i64]) -> PyResult<()>
```

*Defined in `rust/miniproto/src/tl.rs:1415-1426`*

Append a boxed long vector without staging separate wire bytes for service messages

#### Arguments

- `output`: Destination constructor or standalone vector buffer.
- `values`: Validated signed 64-bit values.

### `decode_i64_vector_payload()`

```rust
fn decode_i64_vector_payload(payload: &[u8]) -> PyResult<Vec<i64>>
```

*Defined in `rust/miniproto/src/tl.rs:1450-1465`*

Decodes the validated payload of a signed 64-bit vector without copying its input

#### Arguments

- `payload`: Validated vector element bytes with a length divisible by eight

### `decode_vector_layout()`

```rust
fn decode_vector_layout(data: &[u8], offset: usize, element_width: usize) -> PyResult<(usize, usize, usize)>
```

*Defined in `rust/miniproto/src/tl.rs:1480-1494`*

Validates a generic vector header and returns its count, payload start and next offset.

Returns `ValueError` for a wrong constructor, negative/excessive count or arithmetic overflow.
The subtraction used to calculate remaining bytes cannot underflow: the preceding checked
header slice exists only when `payload_offset <= data.len()`. This function has no panic path
for externally supplied `data`; its `expect` calls follow exact-width checked slices.

#### Arguments

- `data`: Complete TL input buffer.
- `offset`: Byte offset at which the vector constructor id starts.
- `element_width`: Nonzero byte width of one decoded element; callers use 4 or 8. A zero width
  would panic in the remaining-bytes division and is therefore an internal precondition.

### `vector_bounds()`

```rust
fn vector_bounds(header: [u8; 8], payload_offset: usize, input_length: usize, element_width: usize) -> PyResult<(usize, usize, usize)>
```

*Defined in `rust/miniproto/src/tl.rs:1504-1534`*

Validate the signed vector count against the complete enclosing buffer before allocating values

#### Arguments

- `header`: Exact vector constructor and count words.
- `payload_offset`: Checked position immediately after the header.
- `input_length`: Size of the enclosing wire buffer.
- `element_width`: Byte size of a single encoded integer.

### `normalize_offset()`

```rust
fn normalize_offset(offset: i128) -> PyResult<usize>
```

*Defined in `rust/miniproto/src/tl.rs:1543-1547`*

Converts the Python-facing signed offset to a safe Rust index.

Returns `ValueError` for negative or unrepresentable offsets.

#### Arguments

- `offset`: Python-facing signed byte offset to convert.

### `validate_vector_allocation()`

```rust
fn validate_vector_allocation(count: usize, element_width: usize) -> PyResult<()>
```

*Defined in `rust/miniproto/src/tl.rs:1557-1565`*

Checks that a decoded vector's requested allocation fits the platform's `isize` limit.

Returns `ValueError` before allocation on overflow or an excessive capacity.

#### Arguments

- `count`: Number of vector elements requested by decoded wire data.
- `element_width`: Byte width of one element used for capacity calculation.

### `checked_vector_capacity()`

```rust
fn checked_vector_capacity(count: usize, element_width: usize) -> PyResult<usize>
```

*Defined in `rust/miniproto/src/tl.rs:1575-1587`*

Computes encoder capacity including the eight-byte TL vector header.

Returns `ValueError` when the count cannot fit signed TL `int` or the capacity is excessive.

#### Arguments

- `count`: Number of vector elements to encode.
- `element_width`: Byte width of one serialized element.

## Constants

### `TL_VECTOR_CONSTRUCTOR_ID`
```rust
const TL_VECTOR_CONSTRUCTOR_ID: u32 = 481_674_261u32;
```

*Defined in `rust/miniproto/src/tl.rs:19`*

Constructor identifier serialized before every generic TL `Vector`.

### `MAX_TL_BYTES_LENGTH`
```rust
const MAX_TL_BYTES_LENGTH: usize = 16_777_215usize;
```

*Defined in `rust/miniproto/src/tl.rs:21`*

Largest byte-string payload representable by TL's three-byte long length prefix.

### `MAX_CONTAINER_MESSAGES`
```rust
const MAX_CONTAINER_MESSAGES: usize = 1_024usize;
```

*Defined in `rust/miniproto/src/tl.rs:23`*

MTProto limits for a single service message

### `MAX_SERVICE_MESSAGE_IDS`
```rust
const MAX_SERVICE_MESSAGE_IDS: usize = 8_192usize;
```

*Defined in `rust/miniproto/src/tl.rs:25`*

Maximum number of message identifiers or status bytes in one MTProto service vector

### `MSGS_ACK_ID`
```rust
const MSGS_ACK_ID: u32 = 1_658_238_041u32;
```

*Defined in `rust/miniproto/src/tl.rs:27`*

Constructor ID for MTProto acknowledgement vectors

### `MSGS_STATE_REQ_ID`
```rust
const MSGS_STATE_REQ_ID: u32 = 3_664_378_706u32;
```

*Defined in `rust/miniproto/src/tl.rs:29`*

Constructor ID for MTProto message status queries

### `MSGS_STATE_INFO_ID`
```rust
const MSGS_STATE_INFO_ID: u32 = 81_704_317u32;
```

*Defined in `rust/miniproto/src/tl.rs:31`*

Constructor ID for status replies correlated with a request

### `MSG_RESEND_REQ_ID`
```rust
const MSG_RESEND_REQ_ID: u32 = 2_105_940_488u32;
```

*Defined in `rust/miniproto/src/tl.rs:33`*

Constructor ID for MTProto retransmission requests
