# miniproto_native::crypto::aes_256_ige_decrypt()

Source: https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto/aes-256-ige-decrypt/

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/crypto.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/crypto.rs#L336)
- Python exposure: `miniproto._native.aes_256_ige_decrypt` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn aes_256_ige_decrypt(py: _, ciphertext: _, key: _, iv: _) -> _
```

## Arguments

- `py`: The acquired GIL token used to detach large decryption work.
- `ciphertext`: AES-block-aligned bytes to decrypt.
- `key`: The 32-byte AES-256 key.
- `iv`: The 32-byte AES-IGE initialization vector.

### `aes_256_ige_decrypt()`

```rust
fn aes_256_ige_decrypt<'py>(py: Python<'py>, ciphertext: std::borrow::Cow<'_, [u8]>, key: std::borrow::Cow<'_, [u8]>, iv: std::borrow::Cow<'_, [u8]>) -> PyResult<Bound<'py, pyo3::types::PyBytes>>
```

*Defined in `rust/miniproto/src/crypto.rs:336-349`*

Decrypts block-aligned bytes with Python `aes_256_ige_decrypt`.

Requires a 32-byte key and IV; returns `ValueError` for invalid lengths and releases the GIL
for large ciphertexts.

#### Arguments

- `py`: The acquired GIL token used to detach large decryption work.
- `ciphertext`: AES-block-aligned bytes to decrypt.
- `key`: The 32-byte AES-256 key.
- `iv`: The 32-byte AES-IGE initialization vector.
