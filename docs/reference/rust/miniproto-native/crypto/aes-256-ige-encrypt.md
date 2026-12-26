---
title: "miniproto_native::crypto::aes_256_ige_encrypt"
description: "Encrypts block-aligned bytes with Python `aes_256_ige_encrypt`."
generated: true
editUrl: false
language: "rust"
kind: "function"
qualified_name: "miniproto_native::crypto::aes_256_ige_encrypt"
source_path: "rust/miniproto/src/crypto.rs"
source_url: "https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/crypto.rs#L308"
aliases: ["miniproto._native.aes_256_ige_encrypt"]
python_visible: true
---

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/crypto.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/crypto.rs#L308)
- Python exposure: `miniproto._native.aes_256_ige_encrypt` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn aes_256_ige_encrypt(py: _, plaintext: _, key: _, iv: _) -> _
```

## Arguments

- `py`: The acquired GIL token used to detach large encryption work.
- `plaintext`: AES-block-aligned bytes to encrypt.
- `key`: The 32-byte AES-256 key.
- `iv`: The 32-byte AES-IGE initialization vector.

### `aes_256_ige_encrypt()`

```rust
fn aes_256_ige_encrypt<'py>(py: Python<'py>, plaintext: std::borrow::Cow<'_, [u8]>, key: std::borrow::Cow<'_, [u8]>, iv: std::borrow::Cow<'_, [u8]>) -> PyResult<Bound<'py, pyo3::types::PyBytes>>
```

*Defined in `rust/miniproto/src/crypto.rs:308-322`*

Encrypts block-aligned bytes with Python `aes_256_ige_encrypt`.

Requires a 32-byte key and IV; returns `ValueError` for invalid lengths and releases the GIL
for large plaintexts.

#### Arguments

- `py`: The acquired GIL token used to detach large encryption work.
- `plaintext`: AES-block-aligned bytes to encrypt.
- `key`: The 32-byte AES-256 key.
- `iv`: The 32-byte AES-IGE initialization vector.
