# miniproto_native::tl::tl_decode_uint()

Source: https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-decode-uint/

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/tl.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/tl.rs#L888)
- Python exposure: `miniproto._native.tl_decode_uint` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn tl_decode_uint(data: &[u8], offset: i128) -> _
```

## Arguments

- `data`: TL bytes containing a four-byte unsigned integer.
- `offset`: Byte offset at which the integer starts.

### `tl_decode_uint()`

```rust
fn tl_decode_uint(data: &[u8], offset: i128) -> PyResult<(u32, usize)>
```

*Defined in `rust/miniproto/src/tl.rs:888-892`*

Decodes Python `tl_decode_uint(data, offset)` and returns `(value, next_offset)` or `ValueError`.

#### Arguments

- `data`: TL bytes containing a four-byte unsigned integer.
- `offset`: Byte offset at which the integer starts.
