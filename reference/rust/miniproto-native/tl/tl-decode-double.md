# miniproto_native::tl::tl_decode_double()

Source: https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-decode-double/

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/tl.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/tl.rs#L990)
- Python exposure: `miniproto._native.tl_decode_double` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn tl_decode_double(data: &[u8], offset: i128) -> _
```

## Arguments

- `data`: TL bytes containing an eight-byte double.
- `offset`: Byte offset at which the double starts.

### `tl_decode_double()`

```rust
fn tl_decode_double(data: &[u8], offset: i128) -> PyResult<(f64, usize)>
```

*Defined in `rust/miniproto/src/tl.rs:990-994`*

Decodes Python `tl_decode_double(data, offset)` and returns `(value, next_offset)` or `ValueError`.

#### Arguments

- `data`: TL bytes containing an eight-byte double.
- `offset`: Byte offset at which the double starts.
