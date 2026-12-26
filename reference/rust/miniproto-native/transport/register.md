# miniproto_native::transport::register()

Source: https://edm115.github.io/miniproto/reference/rust/miniproto-native/transport/register/

## Provenance

- Rust visibility: `public`
- Source: [`rust/miniproto/src/transport.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/transport.rs#L42)
- Python exposure: Not evidenced by static PyO3 attributes.

## Signature

```rust
fn register(m: &_) -> _
```

## Arguments

- `m`: The Python extension module receiving the transport exports.

### `register()`

```rust
fn register(m: &Bound<'_, pyo3::types::PyModule>) -> PyResult<()>
```

*Defined in `rust/miniproto/src/transport.rs:42-46`*

Registers Python `TransportCodec` and `quick_ack_token` on `miniproto._native`.

Returns a PyO3 exception if either export cannot be installed.

#### Arguments

- `m`: The Python extension module receiving the transport exports.
