# miniproto_native::tl::tl_encode_uint()

Source: https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-encode-uint/

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/tl.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/tl.rs#L877)
- Python exposure: `miniproto._native.tl_encode_uint` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn tl_encode_uint(value: u32) -> _
```

## Arguments

- `value`: Unsigned 32-bit integer to serialize.

### `tl_encode_uint()`

```rust
fn tl_encode_uint(value: u32) -> Vec<u8>
```

*Defined in `rust/miniproto/src/tl.rs:877-879`*

Encodes Python `tl_encode_uint(value)` as a four-byte little-endian unsigned integer.

#### Arguments

- `value`: Unsigned 32-bit integer to serialize.
