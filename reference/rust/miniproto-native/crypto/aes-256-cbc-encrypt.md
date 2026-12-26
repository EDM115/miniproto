# miniproto_native::crypto::aes_256_cbc_encrypt()

Source: https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto/aes-256-cbc-encrypt/

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/crypto.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/crypto.rs#L363)
- Python exposure: `miniproto._native.aes_256_cbc_encrypt` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn aes_256_cbc_encrypt(py: _, plaintext: _, key: _, iv: _) -> _
```

## Arguments

- `py`: The acquired GIL token used to detach large encryption work.
- `plaintext`: AES-block-aligned bytes to encrypt.
- `key`: The 32-byte AES-256 key.
- `iv`: The 16-byte CBC initialization vector.

### `aes_256_cbc_encrypt()`

```rust
fn aes_256_cbc_encrypt<'py>(py: Python<'py>, plaintext: std::borrow::Cow<'_, [u8]>, key: std::borrow::Cow<'_, [u8]>, iv: std::borrow::Cow<'_, [u8]>) -> PyResult<Bound<'py, pyo3::types::PyBytes>>
```

*Defined in `rust/miniproto/src/crypto.rs:363-376`*

Encrypts block-aligned bytes with Python `aes_256_cbc_encrypt` without padding.

Requires 32-byte key and 16-byte IV inputs; invalid lengths become `ValueError` and large
plaintexts release the GIL.

#### Arguments

- `py`: The acquired GIL token used to detach large encryption work.
- `plaintext`: AES-block-aligned bytes to encrypt.
- `key`: The 32-byte AES-256 key.
- `iv`: The 16-byte CBC initialization vector.
