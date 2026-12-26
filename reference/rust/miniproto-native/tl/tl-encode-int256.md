# miniproto_native::tl::tl_encode_int256()

Source: https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-encode-int256/

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/tl.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/tl.rs#L953)
- Python exposure: `miniproto._native.tl_encode_int256` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn tl_encode_int256(value: &_) -> _
```

## Arguments

- `value`: Python integer to convert to exactly 32 little-endian bytes.

### `tl_encode_int256()`

```rust
fn tl_encode_int256(value: &Bound<'_, PyAny>) -> PyResult<Vec<u8>>
```

*Defined in `rust/miniproto/src/tl.rs:953-955`*

Encodes Python `tl_encode_int256(value)` to 32 little-endian bytes via `int.to_bytes`.

Python raises if `value` cannot fit the requested unsigned representation.

#### Arguments

- `value`: Python integer to convert to exactly 32 little-endian bytes.
