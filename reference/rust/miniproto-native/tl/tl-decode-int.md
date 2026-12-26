# miniproto_native::tl::tl_decode_int()

Source: https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-decode-int/

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/tl.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/tl.rs#L865)
- Python exposure: `miniproto._native.tl_decode_int` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn tl_decode_int(data: &[u8], offset: i128) -> _
```

## Arguments

- `data`: TL bytes containing a four-byte signed integer.
- `offset`: Byte offset at which the integer starts.

### `tl_decode_int()`

```rust
fn tl_decode_int(data: &[u8], offset: i128) -> PyResult<(i32, usize)>
```

*Defined in `rust/miniproto/src/tl.rs:865-869`*

Decodes Python `tl_decode_int(data, offset)` and returns `(value, next_offset)` or `ValueError`.

#### Arguments

- `data`: TL bytes containing a four-byte signed integer.
- `offset`: Byte offset at which the integer starts.
