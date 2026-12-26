# miniproto_native::tl::tl_encode_double()

Source: https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-encode-double/

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/tl.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/tl.rs#L979)
- Python exposure: `miniproto._native.tl_encode_double` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn tl_encode_double(value: f64) -> _
```

## Arguments

- `value`: Double-precision value to serialize.

### `tl_encode_double()`

```rust
fn tl_encode_double(value: f64) -> Vec<u8>
```

*Defined in `rust/miniproto/src/tl.rs:979-981`*

Encodes Python `tl_encode_double(value)` as eight IEEE-754 little-endian bytes.

#### Arguments

- `value`: Double-precision value to serialize.
