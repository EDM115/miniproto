# miniproto_native::crypto::sha256_digest()

Source: https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto/sha256-digest/

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/crypto.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/crypto.rs#L150)
- Python exposure: `miniproto._native.sha256_digest` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn sha256_digest(py: _, data: _) -> _
```

## Arguments

- `py`: The acquired GIL token used to detach a large hash operation.
- `data`: Bytes to hash.

### `sha256_digest()`

```rust
fn sha256_digest(py: Python<'_>, data: std::borrow::Cow<'_, [u8]>) -> Vec<u8>
```

*Defined in `rust/miniproto/src/crypto.rs:150-152`*

Computes Python `sha256_digest(data)` and returns the 32-byte SHA-256 digest.

Large inputs are hashed with the GIL released.

#### Arguments

- `py`: The acquired GIL token used to detach a large hash operation.
- `data`: Bytes to hash.
