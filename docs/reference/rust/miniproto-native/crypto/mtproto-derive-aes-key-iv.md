---
title: "miniproto_native::crypto::mtproto_derive_aes_key_iv"
description: "Derives the AES-256 key and IV used by Python `mtproto_derive_aes_key_iv`."
generated: true
editUrl: false
language: "rust"
kind: "function"
qualified_name: "miniproto_native::crypto::mtproto_derive_aes_key_iv"
source_path: "rust/miniproto/src/crypto.rs"
source_url: "https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/crypto.rs#L206"
aliases: ["miniproto._native.mtproto_derive_aes_key_iv"]
python_visible: true
---

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/crypto.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/crypto.rs#L206)
- Python exposure: `miniproto._native.mtproto_derive_aes_key_iv` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn mtproto_derive_aes_key_iv(py: _, auth_key: _, msg_key: _, client_to_server: bool) -> _
```

## Arguments

- `py`: The acquired GIL token retained by this bounded-size operation.
- `auth_key`: The 256-byte MTProto authorization key.
- `msg_key`: The 16-byte MTProto message key.
- `client_to_server`: Selects the directional MTProto key offset.

### `mtproto_derive_aes_key_iv()`

```rust
fn mtproto_derive_aes_key_iv(py: Python<'_>, auth_key: std::borrow::Cow<'_, [u8]>, msg_key: std::borrow::Cow<'_, [u8]>, client_to_server: bool) -> PyResult<([u8; 32], [u8; 32])>
```

*Defined in `rust/miniproto/src/crypto.rs:206-222`*

Derives the AES-256 key and IV used by Python `mtproto_derive_aes_key_iv`.

Returns `(key, iv)` after validating both inputs. Valid inputs total 272 bytes (`auth_key` 256 plus `msg_key` 16), so successful derivations run below the detach threshold.

#### Arguments

- `py`: The acquired GIL token retained by this bounded-size operation.
- `auth_key`: The 256-byte MTProto authorization key.
- `msg_key`: The 16-byte MTProto message key.
- `client_to_server`: Selects the directional MTProto key offset.
