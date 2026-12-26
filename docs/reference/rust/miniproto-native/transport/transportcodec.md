---
title: "miniproto_native::transport::TransportCodec"
description: "Python-visible incremental TCP framing codec, exported as `miniproto._native.TransportCodec`."
generated: true
editUrl: false
language: "rust"
kind: "struct"
qualified_name: "miniproto_native::transport::TransportCodec"
source_path: "rust/miniproto/src/transport.rs"
source_url: "https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/transport.rs#L172"
aliases: ["miniproto._native.TransportCodec"]
python_visible: true
---

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/transport.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/transport.rs#L172)
- Python exposure: `miniproto._native.TransportCodec` (confirmed from adjacent PyO3 attributes)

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
