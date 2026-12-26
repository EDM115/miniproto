# miniproto_native::transport::TransportCodec::encode_envelope()

Source: https://edm115.github.io/miniproto/reference/rust/miniproto-native/transport/transportcodec/encode-envelope/

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/transport.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/transport.rs#L230)
- Python exposure: `miniproto._native.TransportCodec.encode_envelope` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn encode_envelope(self: &Self, py: _, payload: &[u8], quick_ack: bool) -> _
```

## Arguments

- `py`: Attached interpreter used to allocate only the header and trailer.
- `payload`: Unframed MTProto packet whose bytes will be written between the returned parts.
- `quick_ack`: Whether to request an early transport acknowledgement.

- <span id="transportcodec-encode-envelope"></span>`fn encode_envelope<'py>(&self, py: Python<'py>, payload: &[u8], quick_ack: bool) -> PyResult<(Bound<'py, PyBytes>, Bound<'py, PyBytes>)>`

  Return the framing bytes on either side of an immutable payload for a vectored write

  

  Shares all validation and TCP sequence state with `encode_packet`.

  

  # Arguments

  

  - `py`: Attached interpreter used to allocate only the header and trailer.

  - `payload`: Unframed MTProto packet whose bytes will be written between the returned parts.

  - `quick_ack`: Whether to request an early transport acknowledgement.
