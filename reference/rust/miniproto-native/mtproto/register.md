# miniproto_native::mtproto::register()

Source: https://edm115.github.io/miniproto/reference/rust/miniproto-native/mtproto/register/

## Provenance

- Rust visibility: `public`
- Source: [`rust/miniproto/src/mtproto.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/mtproto.rs#L74)
- Python exposure: Not evidenced by static PyO3 attributes.

## Signature

```rust
fn register(m: &_) -> _
```

## Arguments

- `m`: The Python extension module to receive the envelope callables.

### `register()`

```rust
fn register(m: &Bound<'_, pyo3::types::PyModule>) -> PyResult<()>
```

*Defined in `rust/miniproto/src/mtproto.rs:74-80`*

Adds the Python-visible MTProto envelope functions to `miniproto._native`.

Returns a Python exception when PyO3 cannot register a callable.

#### Arguments

- `m`: The Python extension module to receive the envelope callables.
