# miniproto_native::tl::tl_encode_long()

Source: https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-encode-long/

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/tl.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/tl.rs#L900)
- Python exposure: `miniproto._native.tl_encode_long` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn tl_encode_long(value: i64) -> _
```

## Arguments

- `value`: Signed 64-bit integer to serialize.

### `tl_encode_long()`

```rust
fn tl_encode_long(value: i64) -> Vec<u8>
```

*Defined in `rust/miniproto/src/tl.rs:900-902`*

Encodes Python `tl_encode_long(value)` as an eight-byte little-endian signed integer.

#### Arguments

- `value`: Signed 64-bit integer to serialize.
