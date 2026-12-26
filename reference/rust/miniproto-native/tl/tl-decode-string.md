# miniproto_native::tl::tl_decode_string()

Source: https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-decode-string/

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/tl.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/tl.rs#L1040)
- Python exposure: `miniproto._native.tl_decode_string` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn tl_decode_string(data: &[u8], offset: i128) -> _
```

## Arguments

- `data`: TL bytes containing one length-prefixed string field.
- `offset`: Byte offset at which the field starts.

### `tl_decode_string()`

```rust
fn tl_decode_string(data: &[u8], offset: i128) -> PyResult<(&str, usize)>
```

*Defined in `rust/miniproto/src/tl.rs:1040-1046`*

Decodes Python `tl_decode_string(data, offset)` as UTF-8 and returns it with the next offset.

Returns `ValueError` for malformed TL data or non-UTF-8 payload bytes.

#### Arguments

- `data`: TL bytes containing one length-prefixed string field.
- `offset`: Byte offset at which the field starts.
