# miniproto_native::tl::tl_decode_long()

Source: https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-decode-long/

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/tl.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/tl.rs#L911)
- Python exposure: `miniproto._native.tl_decode_long` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn tl_decode_long(data: &[u8], offset: i128) -> _
```

## Arguments

- `data`: TL bytes containing an eight-byte signed integer.
- `offset`: Byte offset at which the integer starts.

### `tl_decode_long()`

```rust
fn tl_decode_long(data: &[u8], offset: i128) -> PyResult<(i64, usize)>
```

*Defined in `rust/miniproto/src/tl.rs:911-915`*

Decodes Python `tl_decode_long(data, offset)` and returns `(value, next_offset)` or `ValueError`.

#### Arguments

- `data`: TL bytes containing an eight-byte signed integer.
- `offset`: Byte offset at which the integer starts.
