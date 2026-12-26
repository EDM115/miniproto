# miniproto_native::transport::TransportCodec::feed_data()

Source: https://edm115.github.io/miniproto/reference/rust/miniproto-native/transport/transportcodec/feed-data/

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/transport.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/transport.rs#L250)
- Python exposure: `miniproto._native.TransportCodec.feed_data` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn feed_data(self: &Self, py: _, data: &[u8]) -> _
```

## Arguments

- `py`: Attached interpreter used to copy complete payloads into immutable Python bytes.
- `data`: Newly received TCP bytes, possibly ending mid-frame.

- <span id="transportcodec-feed-data"></span>`fn feed_data<'py>(&self, py: Python<'py>, data: &[u8]) -> PyResult<Vec<(u8, Bound<'py, pyo3::types::PyBytes>, i64, bool)>>`

  Feeds Python `feed_data(data)` and returns tagged native event tuples.

  

  Tuple kinds are `0` payload, `1` quick ACK and `2` negative transport error. It preserves

  incomplete trailing bytes for the next call and raises Python errors for invalid framing.

  

  # Arguments

  

  - `py`: Attached interpreter used to copy complete payloads into immutable Python bytes.

  - `data`: Newly received TCP bytes, possibly ending mid-frame.
