# miniproto_native::transport::TransportCodec::encode_packet()

Source: https://edm115.github.io/miniproto/reference/rust/miniproto-native/transport/transportcodec/encode-packet/

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/transport.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/transport.rs#L211)
- Python exposure: `miniproto._native.TransportCodec.encode_packet` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn encode_packet(self: &Self, py: _, payload: &[u8], quick_ack: bool) -> _
```

## Arguments

- `py`: Attached interpreter used to allocate the contiguous output.
- `payload`: Complete MTProto payload to frame.
- `quick_ack`: Whether to set the outbound quick-ACK request bit where the mode supports it.

- <span id="transportcodec-encode-packet"></span>`fn encode_packet<'py>(&self, py: Python<'py>, payload: &[u8], quick_ack: bool) -> PyResult<Bound<'py, PyBytes>>`

  Encodes Python `encode_packet(payload, quick_ack=False)` into a single TCP frame.

  

  Returns `ValueError` for empty, misaligned or oversized payloads, an unsupported quick ACK, length overflow or operating-system randomness failure in padded mode.

  

  # Arguments

  

  - `py`: Attached interpreter used to allocate the contiguous output.

  - `payload`: Complete MTProto payload to frame.

  - `quick_ack`: Whether to set the outbound quick-ACK request bit where the mode supports it.
