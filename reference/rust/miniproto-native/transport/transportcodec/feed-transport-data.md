# miniproto_native::transport::TransportCodec::feed_transport_data()

Source: https://edm115.github.io/miniproto/reference/rust/miniproto-native/transport/transportcodec/feed-transport-data/

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/transport.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/transport.rs#L276)
- Python exposure: `miniproto._native.TransportCodec.feed_transport_data` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn feed_transport_data(self: &Self, py: _, data: &[u8]) -> _
```

## Arguments

- `py`: Attached interpreter used to create each event directly from its validated wire slice.
- `data`: Newly received TCP bytes, possibly ending mid-frame.

- <span id="transportcodec-feed-transport-data"></span>`fn feed_transport_data<'py>(&self, py: Python<'py>, data: &[u8]) -> PyResult<Vec<Bound<'py, PyAny>>>`

  Feeds client-side `feed_transport_data(data)` and returns bytes or integer Python events

  

  # Arguments

  

  - `py`: Attached interpreter used to create each event directly from its validated wire slice.

  - `data`: Newly received TCP bytes, possibly ending mid-frame.
