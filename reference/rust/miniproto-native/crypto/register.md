# miniproto_native::crypto::register()

Source: https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto/register/

## Provenance

- Rust visibility: `public`
- Source: [`rust/miniproto/src/crypto.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/crypto.rs#L99)
- Python exposure: Not evidenced by static PyO3 attributes.

## Signature

```rust
fn register(m: &_) -> _
```

## Arguments

- `m`: The Python extension module receiving the crypto callables.

### `register()`

```rust
fn register(m: &Bound<'_, pyo3::types::PyModule>) -> PyResult<()>
```

*Defined in `rust/miniproto/src/crypto.rs:99-119`*

Registers this module's fallback-compatible Python callables on `miniproto._native`.

Returns a PyO3 exception if a callable cannot be added to `m`.

#### Arguments

- `m`: The Python extension module receiving the crypto callables.
