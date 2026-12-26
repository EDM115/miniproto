---
title: "miniproto_native::transport::quick_ack_token"
description: "Computes the flagged quick-ACK token for Python `quick_ack_token`."
generated: true
editUrl: false
language: "rust"
kind: "function"
qualified_name: "miniproto_native::transport::quick_ack_token"
source_path: "rust/miniproto/src/transport.rs"
source_url: "https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/transport.rs#L59"
aliases: ["miniproto._native.quick_ack_token"]
python_visible: true
---

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/transport.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/transport.rs#L59)
- Python exposure: `miniproto._native.quick_ack_token` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn quick_ack_token(py: _, auth_key: _, encrypted_packet: _) -> _
```

## Arguments

- `py`: Acquired Python token used to detach hashing for sufficiently large packets.
- `auth_key`: 256-byte MTProto authorization key used by the quick-ACK hash schedule.
- `encrypted_packet`: Complete client-to-server packet whose decrypted and padded payload determines the token.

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
