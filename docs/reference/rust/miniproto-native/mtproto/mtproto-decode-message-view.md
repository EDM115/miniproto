---
title: "miniproto_native::mtproto::mtproto_decode_message_view"
description: "Authenticate and parse one packet without copying its body out of the plaintext buffer"
generated: true
editUrl: false
language: "rust"
kind: "function"
qualified_name: "miniproto_native::mtproto::mtproto_decode_message_view"
source_path: "rust/miniproto/src/mtproto.rs"
source_url: "https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/mtproto.rs#L229"
aliases: ["miniproto._native.mtproto_decode_message_view"]
python_visible: true
---

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/mtproto.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/mtproto.rs#L229)
- Python exposure: `miniproto._native.mtproto_decode_message_view` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn mtproto_decode_message_view(py: _, auth_key: _, packet: _, client_to_server: bool) -> _
```

## Arguments

- `py`: Attached Python thread allocating the private decryption buffer.
- `auth_key`: The 256-byte authorization key expected by the packet.
- `packet`: Complete encrypted MTProto packet.
- `client_to_server`: Selects the directional key schedule.

### `mtproto_decode_message_view()`

```rust
fn mtproto_decode_message_view<'py>(py: Python<'py>, auth_key: std::borrow::Cow<'_, [u8]>, packet: std::borrow::Cow<'_, [u8]>, client_to_server: bool) -> PyResult<([u8; 8], u64, u64, i64, i32, Bound<'py, pyo3::types::PyBytes>, usize)>
```

*Defined in `rust/miniproto/src/mtproto.rs:229-252`*

Authenticate and parse one packet without copying its body out of the plaintext buffer

Returns the five envelope fields, the complete immutable inner envelope and the validated padding offset. The body starts at byte 32.

#### Arguments

- `py`: Attached Python thread allocating the private decryption buffer.
- `auth_key`: The 256-byte authorization key expected by the packet.
- `packet`: Complete encrypted MTProto packet.
- `client_to_server`: Selects the directional key schedule.
