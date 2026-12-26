---
title: "miniproto_native::mtproto::mtproto_encode_message_with_ack"
description: "Encodes one envelope and returns the receipt token derived with its message key."
generated: true
editUrl: false
language: "rust"
kind: "function"
qualified_name: "miniproto_native::mtproto::mtproto_encode_message_with_ack"
source_path: "rust/miniproto/src/mtproto.rs"
source_url: "https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/mtproto.rs#L157"
aliases: ["miniproto._native.mtproto_encode_message_with_ack"]
python_visible: true
---

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/mtproto.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/mtproto.rs#L157)
- Python exposure: `miniproto._native.mtproto_encode_message_with_ack` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn mtproto_encode_message_with_ack(py: _, auth_key: _, server_salt: u64, session_id: u64, msg_id: i64, seq_no: i32, body: _, client_to_server: bool, padding: _) -> _
```

## Arguments

- `py`: Attached Python thread allocating the packet and detaching large encryption work.
- `auth_key`: 256-byte authorization key for the envelope.
- `server_salt`: Unsigned 64-bit server salt.
- `session_id`: Unsigned 64-bit session identifier.
- `msg_id`: Signed MTProto message identifier.
- `seq_no`: Message sequence number.
- `body`: Four-byte-aligned TL body.
- `client_to_server`: Selects the directional MTProto key schedule.
- `padding`: Explicit MTProto padding, or None to generate it.

### `mtproto_encode_message_with_ack()`

```rust
fn mtproto_encode_message_with_ack<'py>(py: Python<'py>, auth_key: std::borrow::Cow<'_, [u8]>, server_salt: u64, session_id: u64, msg_id: i64, seq_no: i32, body: std::borrow::Cow<'_, [u8]>, client_to_server: bool, padding: Option<std::borrow::Cow<'_, [u8]>>) -> PyResult<(Bound<'py, pyo3::types::PyBytes>, u32)>
```

*Defined in `rust/miniproto/src/mtproto.rs:157-182`*

Encodes one envelope and returns the receipt token derived with its message key.

#### Arguments

- `py`: Attached Python thread allocating the packet and detaching large encryption work.
- `auth_key`: 256-byte authorization key for the envelope.
- `server_salt`: Unsigned 64-bit server salt.
- `session_id`: Unsigned 64-bit session identifier.
- `msg_id`: Signed MTProto message identifier.
- `seq_no`: Message sequence number.
- `body`: Four-byte-aligned TL body.
- `client_to_server`: Selects the directional MTProto key schedule.
- `padding`: Explicit MTProto padding, or None to generate it.
