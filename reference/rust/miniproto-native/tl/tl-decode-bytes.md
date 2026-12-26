# miniproto_native::tl::tl_decode_bytes()

Source: https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-decode-bytes/

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/tl.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/tl.rs#L1015)
- Python exposure: `miniproto._native.tl_decode_bytes` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn tl_decode_bytes(data: &[u8], offset: i128) -> _
```

## Arguments

- `data`: TL bytes containing one length-prefixed byte field.
- `offset`: Byte offset at which the field starts.

### `tl_decode_bytes()`

```rust
fn tl_decode_bytes(data: &[u8], offset: i128) -> PyResult<(&[u8], usize)>
```

*Defined in `rust/miniproto/src/tl.rs:1015-1018`*

Decodes Python `tl_decode_bytes(data, offset)` and returns bytes plus the next aligned offset.

Returns `ValueError` for malformed or truncated TL data.

#### Arguments

- `data`: TL bytes containing one length-prefixed byte field.
- `offset`: Byte offset at which the field starts.
