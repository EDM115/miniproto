---
title: "miniproto_native::tl::tl_encode_bytes"
description: "Encodes Python `tl_encode_bytes(value)` with TL's short/long length prefix and zero padding."
generated: true
editUrl: false
language: "rust"
kind: "function"
qualified_name: "miniproto_native::tl::tl_encode_bytes"
source_path: "rust/miniproto/src/tl.rs"
source_url: "https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/tl.rs#L1002"
aliases: ["miniproto._native.tl_encode_bytes"]
python_visible: true
---

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/tl.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/tl.rs#L1002)
- Python exposure: `miniproto._native.tl_encode_bytes` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn tl_encode_bytes(value: &_) -> _
```

## Arguments

- `value`: Must contain at most `2**24 - 1` bytes.

### `tl_encode_bytes()`

```rust
fn tl_encode_bytes<'py>(value: &Bound<'py, PyAny>) -> PyResult<Bound<'py, pyo3::types::PyBytes>>
```

*Defined in `rust/miniproto/src/tl.rs:1002-1004`*

Encodes Python `tl_encode_bytes(value)` with TL's short/long length prefix and zero padding.

#### Arguments

- `value`: Must contain at most `2**24 - 1` bytes.
