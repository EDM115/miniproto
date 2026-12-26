# miniproto_native::tl::tl_decode_int256()

Source: https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl/tl-decode-int256/

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/tl.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/tl.rs#L967)
- Python exposure: `miniproto._native.tl_decode_int256` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn tl_decode_int256(py: _, data: &[u8], offset: i128) -> _
```

## Arguments

- `py`: The acquired GIL token used to construct the Python integer.
- `data`: TL bytes containing a 32-byte integer field.
- `offset`: Byte offset at which the fixed-width field starts.

### `tl_decode_int256()`

```rust
fn tl_decode_int256(py: Python<'_>, data: &[u8], offset: i128) -> PyResult<(Py<PyAny>, usize)>
```

*Defined in `rust/miniproto/src/tl.rs:967-971`*

Decodes Python `tl_decode_int256(data, offset)` to a Python integer and next offset.

Returns `ValueError` for truncated input and holds the GIL to construct the Python integer.

#### Arguments

- `py`: The acquired GIL token used to construct the Python integer.
- `data`: TL bytes containing a 32-byte integer field.
- `offset`: Byte offset at which the fixed-width field starts.
