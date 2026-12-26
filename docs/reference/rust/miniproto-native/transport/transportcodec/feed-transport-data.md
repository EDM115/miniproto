---
title: "miniproto_native::transport::TransportCodec::feed_transport_data"
description: "Feeds client-side `feed_transport_data(data)` and returns bytes or integer Python events"
generated: true
editUrl: false
language: "rust"
kind: "method"
qualified_name: "miniproto_native::transport::TransportCodec::feed_transport_data"
source_path: "rust/miniproto/src/transport.rs"
source_url: "https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/transport.rs#L276"
aliases: ["miniproto._native.TransportCodec.feed_transport_data"]
python_visible: true
---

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
