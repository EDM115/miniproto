# miniproto_native::transport

Source: https://edm115.github.io/miniproto/reference/rust/miniproto-native/transport/

## Provenance

- Rust visibility: `crate`
- Source: [`rust/miniproto/src/transport.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/transport.rs#L1)
- Python exposure: Not evidenced by static PyO3 attributes.

## Documented items

- [`miniproto_native::transport::TransportCodec`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/transport/transportcodec.md)
- [`miniproto_native::transport::quick_ack_token()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/transport/quick-ack-token.md)
- [`miniproto_native::transport::register()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/transport/register.md)

*miniproto_native / [transport](https://edm115.github.io/miniproto/reference/rust/miniproto-native/transport.md)*

---

Registers TCP transport framing callables and the stateful codec class.
Stateful native codecs for Telegram TCP abridged, intermediate, padded-intermediate and full frames.

`miniproto._native.TransportCodec` accepts fragmented input and emits payload, quick-ACK and transport-error events. Its framing validation raises `ValueError`, which the Python adapter converts to `ProtocolValidationError` on receive and `TransportError` on encode. PyO3 conversion errors propagate unchanged.
`FramePump` uses no Python objects. Its Python wrappers remain attached during parsing, encoding and result conversion, holding the GIL on GIL-enabled builds. Quick-ACK hashing can detach for large packets.

## Structs

### `TransportCodec`

```rust
struct TransportCodec {
    decoder: std::sync::Mutex<FramePump>,
    encoder: FrameEncoder,
}
```

*Defined in `rust/miniproto/src/transport.rs:172-177`*

Python-visible incremental TCP framing codec, exported as `miniproto._native.TransportCodec`.

#### Fields

- **`decoder`**: `std::sync::Mutex<FramePump>`

  Stateful native parser and encoder backing this Python object.

- **`encoder`**: `FrameEncoder`

  Outgoing framing state, independent of the receive lock

#### Implementations

- <span id="transportcodec-new"></span>`fn new(mode: &str, max_payload_size: usize, server_side: bool) -> PyResult<Self>`

  Creates `TransportCodec(mode, max_payload_size, server_side=False)`.

  

  An unsupported `mode` or zero payload bound raises `ValueError`. A negative bound or one larger than `usize` raises `OverflowError` during PyO3 conversion.

  

  # Arguments

  

  - `mode`: One of the supported Python TCP mode names.

  - `max_payload_size`: Positive upper bound for decoded application payload bytes.

  - `server_side`: Whether inbound quick-ACK request bits remain payload metadata instead of

    being interpreted as quick-ACK response frames.

- <span id="transportcodec-encode-packet"></span>`fn encode_packet<'py>(&self, py: Python<'py>, payload: &[u8], quick_ack: bool) -> PyResult<Bound<'py, PyBytes>>`

  Encodes Python `encode_packet(payload, quick_ack=False)` into a single TCP frame.

  

  Returns `ValueError` for empty, misaligned or oversized payloads, an unsupported quick ACK, length overflow or operating-system randomness failure in padded mode.

  

  # Arguments

  

  - `py`: Attached interpreter used to allocate the contiguous output.

  - `payload`: Complete MTProto payload to frame.

  - `quick_ack`: Whether to set the outbound quick-ACK request bit where the mode supports it.

- <span id="transportcodec-encode-envelope"></span>`fn encode_envelope<'py>(&self, py: Python<'py>, payload: &[u8], quick_ack: bool) -> PyResult<(Bound<'py, PyBytes>, Bound<'py, PyBytes>)>`

  Return the framing bytes on either side of an immutable payload for a vectored write

  

  Shares all validation and TCP sequence state with `encode_packet`.

  

  # Arguments

  

  - `py`: Attached interpreter used to allocate only the header and trailer.

  - `payload`: Unframed MTProto packet whose bytes will be written between the returned parts.

  - `quick_ack`: Whether to request an early transport acknowledgement.

- <span id="transportcodec-feed-data"></span>`fn feed_data<'py>(&self, py: Python<'py>, data: &[u8]) -> PyResult<Vec<(u8, Bound<'py, pyo3::types::PyBytes>, i64, bool)>>`

  Feeds Python `feed_data(data)` and returns tagged native event tuples.

  

  Tuple kinds are `0` payload, `1` quick ACK and `2` negative transport error. It preserves

  incomplete trailing bytes for the next call and raises Python errors for invalid framing.

  

  # Arguments

  

  - `py`: Attached interpreter used to copy complete payloads into immutable Python bytes.

  - `data`: Newly received TCP bytes, possibly ending mid-frame.

- <span id="transportcodec-feed-transport-data"></span>`fn feed_transport_data<'py>(&self, py: Python<'py>, data: &[u8]) -> PyResult<Vec<Bound<'py, PyAny>>>`

  Feeds client-side `feed_transport_data(data)` and returns bytes or integer Python events

  

  # Arguments

  

  - `py`: Attached interpreter used to create each event directly from its validated wire slice.

  - `data`: Newly received TCP bytes, possibly ending mid-frame.

#### Trait Implementations

##### `impl DerefToPyAny for TransportCodec`

##### `impl IntoPyObject for TransportCodec`

- <span id="transportcodec-intopyobject-type-target"></span>`type Target = TransportCodec`

- <span id="transportcodec-intopyobject-type-output"></span>`type Output = Bound<'py, TransportCodec>`

- <span id="transportcodec-intopyobject-type-error"></span>`type Error = PyErr`

- <span id="transportcodec-intopyobject-into-pyobject"></span>`fn into_pyobject(self, py: ::pyo3::Python<'py>) -> ::pyo3::PyResult<::pyo3::Bound<'py, Self>>`

##### `impl IntoPyObjectExt for TransportCodec`

##### `impl PyClass for TransportCodec`

- <span id="transportcodec-pyclass-const-name"></span>`const NAME: &str`

- <span id="transportcodec-pyclass-type-frozen"></span>`type Frozen = True`

##### `impl PyClassImpl for TransportCodec`

- <span id="transportcodec-pyclassimpl-const-module"></span>`const MODULE: ::core::option::Option<&str>`

- <span id="transportcodec-pyclassimpl-type-layout"></span>`type Layout = <<TransportCodec as PyClassImpl>::BaseNativeType as PyClassBaseType>::Layout`

- <span id="transportcodec-pyclassimpl-type-basetype"></span>`type BaseType = PyAny`

- <span id="transportcodec-pyclassimpl-type-threadchecker"></span>`type ThreadChecker = NoopThreadChecker`

- <span id="transportcodec-pyclassimpl-type-pyclassmutability"></span>`type PyClassMutability = <<PyAny as PyClassBaseType>::PyClassMutability as PyClassMutability>::ImmutableChild`

- <span id="transportcodec-pyclassimpl-type-dict"></span>`type Dict = PyClassDummySlot`

- <span id="transportcodec-pyclassimpl-type-weakref"></span>`type WeakRef = PyClassDummySlot`

- <span id="transportcodec-pyclassimpl-type-basenativetype"></span>`type BaseNativeType = PyAny`

- <span id="transportcodec-pyclassimpl-items-iter"></span>`fn items_iter() -> ::pyo3::impl_::pyclass::PyClassItemsIter`

- <span id="transportcodec-pyclassimpl-const-raw-doc"></span>`const RAW_DOC: &'static ::core::ffi::CStr`

- <span id="transportcodec-pyclassimpl-const-doc"></span>`const DOC: &'static ::core::ffi::CStr`

- <span id="transportcodec-pyclassimpl-lazy-type-object"></span>`fn lazy_type_object() -> &'static ::pyo3::impl_::pyclass::LazyTypeObject<Self>`

- <span id="transportcodec-pyclassimpl-traverse"></span>`fn __traverse__(&self, visit: ::pyo3::gc::PyVisit<'_>) -> ::core::result::Result<(), ::pyo3::gc::PyTraverseError>`

##### `impl PyClassNewTextSignature for TransportCodec`

- <span id="transportcodec-pyclassnewtextsignature-const-text-signature"></span>`const TEXT_SIGNATURE: &'static str`

##### `impl PyErrArguments for TransportCodec`

- <span id="transportcodec-pyerrarguments-arguments"></span>`fn arguments(self, py: Python<'_>) -> Py<PyAny>`

##### `impl PyMethods for ::pyo3::impl_::pyclass::PyClassImplCollector<TransportCodec>`

- <span id="pyo3impl-pyclasspyclassimplcollector-pymethods-py-methods"></span>`fn py_methods(self) -> &'static ::pyo3::impl_::pyclass::PyClassItems`

##### `impl PyTypeCheck for TransportCodec`

- <span id="transportcodec-pytypecheck-type-check"></span>`fn type_check(object: &Bound<'_, PyAny>) -> bool`

- <span id="transportcodec-pytypecheck-classinfo-object"></span>`fn classinfo_object(py: Python<'_>) -> Bound<'_, PyAny>`

##### `impl PyTypeInfo for TransportCodec`

- <span id="transportcodec-pytypeinfo-type-object-raw"></span>`fn type_object_raw(py: ::pyo3::Python<'_>) -> *mut ::pyo3::ffi::PyTypeObject`

##### `impl Same for TransportCodec`

- <span id="transportcodec-same-type-output"></span>`type Output = T`

##### `impl Ungil for TransportCodec`

### `FrameEncoder`

```rust
struct FrameEncoder {
    mode: TransportMode,
    max_payload_size: usize,
    next_sequence: std::sync::atomic::AtomicU32,
}
```

*Defined in `rust/miniproto/src/transport.rs:293-300`*

Outgoing framing parameters and per-connection sequence state

#### Fields

- **`mode`**: `TransportMode`

  TCP framing mode selected for this connection.

- **`max_payload_size`**: `usize`

  Upper bound for the unframed payload size.

- **`next_sequence`**: `std::sync::atomic::AtomicU32`

  Next full frame number, independent of MTProto message sequence numbers

#### Implementations

- <span id="frameencoder-new"></span>`fn new(mode: TransportMode, max_payload_size: usize) -> Self` — [`TransportMode`](#transportmode)

  Initialize a fresh connection with outbound sequence number zero

  

  # Arguments

  

  - `mode`: Transport mode selected for this connection.

  - `max_payload_size`: Upper bound in bytes before adding framing or transport padding.

- <span id="frameencoder-encode-bytes"></span>`fn encode_bytes<'py>(&self, py: Python<'py>, payload: &[u8], quick_ack: bool) -> PyResult<Bound<'py, PyBytes>>`

  Build the complete frame in its Python output allocation

  

  # Arguments

  

  - `py`: Attached interpreter owning the output bytes.

  - `payload`: Unframed MTProto packet.

  - `quick_ack`: Whether to request an early acknowledgement for this packet.

- <span id="frameencoder-frame"></span>`fn frame<T>(&self, payload: &[u8], quick_ack: bool, finish: impl FnOnce(&[u8], &[u8]) -> PyResult<T>) -> PyResult<T>`

  Validate one packet and produce its wire prefix and suffix without copying the payload

  

  # Arguments

  

  - `T`: Output representation chosen by the caller.

  - `payload`: Unframed MTProto packet.

  - `quick_ack`: Whether to request an acknowledgement where supported.

  - `finish`: Constructs a complete frame or separate framing bytes from the same envelope.

#### Trait Implementations

##### `impl Same for FrameEncoder`

- <span id="frameencoder-same-type-output"></span>`type Output = T`

##### `impl Ungil for FrameEncoder`

### `FramePump`

```rust
struct FramePump {
    mode: TransportMode,
    max_payload_size: usize,
    server_side: bool,
    buffer: Vec<u8>,
    required: usize,
    next_sequence: u32,
}
```

*Defined in `rust/miniproto/src/transport.rs:303-316`*

Parser retaining incomplete input without accessing Python objects

#### Fields

- **`mode`**: `TransportMode`

  Framing variant used for every operation.

- **`max_payload_size`**: `usize`

  Maximum permitted decoded MTProto payload size.

- **`server_side`**: `bool`

  Whether inbound quick-ACK request bits represent payload frames rather than ACK responses.

- **`buffer`**: `Vec<u8>`

  Accumulated unconsumed receive bytes.

- **`required`**: `usize`

  Number of bytes needed in a partial frame before another parse can make progress

- **`next_sequence`**: `u32`

  Expected inbound full frame number for this TCP connection

#### Implementations

- <span id="framepump-new"></span>`fn new(mode: TransportMode, max_payload_size: usize, server_side: bool) -> PyResult<Self>` — [`TransportMode`](#transportmode)

  Creates a framed-stream pump after validating its positive payload limit.

  

  Returns `ValueError` for zero `max_payload_size`.

  

  # Arguments

  

  - `mode`: Internal TCP framing strategy for this pump.

  - `max_payload_size`: Positive upper bound for decoded application payload bytes.

  - `server_side`: Whether quick-ACK request bits are decoded as payload metadata.

#### Trait Implementations

##### `impl Same for FramePump`

- <span id="framepump-same-type-output"></span>`type Output = T`

##### `impl Ungil for FramePump`

## Enums

### `TransportMode`

```rust
enum TransportMode {
    Abridged,
    Intermediate,
    PaddedIntermediate,
    Full,
}
```

*Defined in `rust/miniproto/src/transport.rs:102-111`*

Supported Telegram TCP framing modes selected by their Python wire-name strings.

#### Variants

- **`Abridged`**

  TCP abridged framing with a word-count prefix.

- **`Intermediate`**

  TCP intermediate framing with a four-byte byte-count prefix.

- **`PaddedIntermediate`**

  Intermediate framing with up to 15 random padding bytes.

- **`Full`**

  Full framing with per-direction sequence numbers and CRC32

#### Implementations

- <span id="transportmode-parse"></span>`fn parse(value: &str) -> PyResult<Self>`

  Parses one Python transport mode name into its internal framing strategy.

  

  Returns `ValueError` for unsupported values.

  

  # Arguments

  

  - `value`: Python transport mode name to map to a framing variant.

#### Trait Implementations

##### `impl Clone for TransportMode`

- <span id="transportmode-clone"></span>`fn clone(&self) -> Self`

##### `impl Copy for TransportMode`

##### `impl Debug for TransportMode`

- <span id="transportmode-debug-fmt"></span>`fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result`

##### `impl Eq for TransportMode`

##### `impl PartialEq for TransportMode`

- <span id="transportmode-partialeq-eq"></span>`fn eq(&self, other: &Self) -> bool`

##### `impl Same for TransportMode`

- <span id="transportmode-same-type-output"></span>`type Output = T`

##### `impl StructuralPartialEq for TransportMode`

##### `impl Ungil for TransportMode`

### `FrameEvent<T>`

```rust
enum FrameEvent<T> {
    Payload {
        payload: T,
        quick_ack_requested: bool,
    },
    QuickAck(u32),
    TransportError(i32),
}
```

*Defined in `rust/miniproto/src/transport.rs:136-152`*

One native frame-pump result before it is converted to a Python return shape.

#### Variants

- **`Payload`**

  A complete MTProto payload and whether the peer requested a quick ACK.

- **`QuickAck`**

  A quick-ACK token received from the peer.
  
  The contained `u32` is the wire token, including its quick-ACK mask bit.

- **`TransportError`**

  A negative MTProto transport error received in its dedicated wire form.
  
  The contained `i32` is the peer-provided negative transport error code.

#### Trait Implementations

##### `impl<T: fmt::Debug> Debug for FrameEvent<T>`

- <span id="frameevent-debug-fmt"></span>`fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result`

##### `impl<T: cmp::Eq> Eq for FrameEvent<T>`

##### `impl<T: cmp::PartialEq> PartialEq for FrameEvent<T>`

- <span id="frameevent-partialeq-eq"></span>`fn eq(&self, other: &Self) -> bool`

##### `impl<T> Same for FrameEvent<T>`

- <span id="frameevent-same-type-output"></span>`type Output = T`

##### `impl<T: cmp::PartialEq> StructuralPartialEq for FrameEvent<T>`

##### `impl<T> Ungil for FrameEvent<T>`

### `Parsed<'a>`

```rust
enum Parsed<'a> {
    Incomplete(usize),
    Complete(FrameEvent<&'a [u8]>, usize),
}
```

*Defined in `rust/miniproto/src/transport.rs:155-168`*

Result of inspecting the current frame at the front of a receive chunk

#### Variants

- **`Incomplete`**

  The parser must wait for more bytes

- **`Complete`**

  A complete frame passed all validation

#### Trait Implementations

##### `impl Same for Parsed<'a>`

- <span id="parsed-same-type-output"></span>`type Output = T`

##### `impl Ungil for Parsed<'a>`

## Functions

### `register()`

```rust
fn register(m: &Bound<'_, pyo3::types::PyModule>) -> PyResult<()>
```

*Defined in `rust/miniproto/src/transport.rs:42-46`*

Registers Python `TransportCodec` and `quick_ack_token` on `miniproto._native`.

Returns a PyO3 exception if either export cannot be installed.

#### Arguments

- `m`: The Python extension module receiving the transport exports.

### `quick_ack_token()`

```rust
fn quick_ack_token(py: Python<'_>, auth_key: std::borrow::Cow<'_, [u8]>, encrypted_packet: std::borrow::Cow<'_, [u8]>) -> PyResult<u32>
```

*Defined in `rust/miniproto/src/transport.rs:59-68`*

Computes the flagged quick-ACK token for Python `quick_ack_token`.

The 256-byte `auth_key` and nonempty encrypted portion of `encrypted_packet` are validated.
Returns the token with the quick-ACK bit set or `ValueError` for invalid packet/key input.

#### Arguments

- `py`: Acquired Python token used to detach hashing for sufficiently large packets.
- `auth_key`: 256-byte MTProto authorization key used by the quick-ACK hash schedule.
- `encrypted_packet`: Complete client-to-server packet whose decrypted and padded payload determines the token.

### `__pyfunction_quick_ack_token`

```rust
unsafe fn __pyfunction_quick_ack_token<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/transport.rs:58`*

### `quick_ack_token_raw()`

```rust
fn quick_ack_token_raw(auth_key: &[u8], encrypted_packet: &[u8]) -> PyResult<u32>
```

*Defined in `rust/miniproto/src/transport.rs:76-98`*

Computes a quick-ACK token without Python argument conversion or GIL interaction.

#### Arguments

- `auth_key`: 256-byte MTProto authorization key used by the quick-ACK hash schedule.
- `encrypted_packet`: Complete client-to-server packet whose decrypted and padded payload determines the token.

### `padded_packet_length()`

```rust
fn padded_packet_length(payload: &[u8]) -> PyResult<usize>
```

*Defined in `rust/miniproto/src/transport.rs:775-802`*

Determines the embedded MTProto packet length within a padded-intermediate payload.

Returns `ValueError` for malformed unencrypted or encrypted packet shapes; it deliberately
does not treat arbitrary encrypted payload bytes as transport error indicators.

#### Arguments

- `payload`: Padded-intermediate contents containing an embedded MTProto packet and suffix.

### `to_fixed()`

```rust
fn to_fixed<const N: usize>(data: &[u8]) -> PyResult<[u8; N]>
```

*Defined in `rust/miniproto/src/transport.rs:812-815`*

Converts a slice to an exact fixed-width array for frame header decoding.

Returns `ValueError` rather than panicking on an unexpected length.

#### Arguments

- `N`: Compile-time width required by the caller.
- `data`: Slice expected to contain exactly `N` bytes.

## Type Aliases

### `PythonFrameEvent<'py>`

```rust
type PythonFrameEvent<'py> = (u8, Bound<'py, pyo3::types::PyBytes>, i64, bool);
```

*Defined in `rust/miniproto/src/transport.rs:33`*

Python `feed_data` event tuple: kind, payload, numeric detail, quick-ACK request flag.

## Constants

### `ABRIDGED_LONG_MARKER`
```rust
const ABRIDGED_LONG_MARKER: u8 = 127u8;
```

*Defined in `rust/miniproto/src/transport.rs:21`*

Abridged header byte that introduces its three-byte word-length form.

### `QUICK_ACK_MASK`
```rust
const QUICK_ACK_MASK: u32 = 2_147_483_648u32;
```

*Defined in `rust/miniproto/src/transport.rs:23`*

Wire bit that asks the peer to return a quick-ACK token.

### `PADDED_QUICK_ACK_MARKER`
```rust
const PADDED_QUICK_ACK_MARKER: [u8; 4];
```

*Defined in `rust/miniproto/src/transport.rs:25`*

Padded-intermediate payload marker identifying a quick-ACK response.

### `MAX_TRANSPORT_PADDING`
```rust
const MAX_TRANSPORT_PADDING: usize = 15usize;
```

*Defined in `rust/miniproto/src/transport.rs:27`*

Maximum random padding bytes allowed by padded-intermediate TCP framing.

### `FULL_OVERHEAD`
```rust
const FULL_OVERHEAD: usize = 12usize;
```

*Defined in `rust/miniproto/src/transport.rs:29`*

Full framing adds the total length, sequence number and CRC32

### `RETAINED_BUFFER_LIMIT`
```rust
const RETAINED_BUFFER_LIMIT: usize = 1_048_576usize;
```

*Defined in `rust/miniproto/src/transport.rs:31`*

Largest drained receive-buffer allocation retained for later chunks.
