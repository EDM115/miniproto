---
title: "miniproto_native::tl::tl_encode_string"
description: "Encodes Python `tl_encode_string(value)` as UTF-8 TL bytes."
generated: true
editUrl: false
language: "rust"
kind: "function"
qualified_name: "miniproto_native::tl::tl_encode_string"
source_path: "rust/miniproto/src/tl.rs"
source_url: "https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/tl.rs#L1027"
aliases: ["miniproto._native.tl_encode_string"]
python_visible: true
---

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/tl.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/tl.rs#L1027)
- Python exposure: `miniproto._native.tl_encode_string` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn tl_encode_string(py: _, value: &str) -> _
```

## Arguments

- `py`: Attached interpreter token used to allocate the result.
- `value`: Its UTF-8 encoding must contain at most `2**24 - 1` bytes.

### `tl_encode_string()`

```rust
fn tl_encode_string<'py>(py: Python<'py>, value: &str) -> PyResult<Bound<'py, pyo3::types::PyBytes>>
```

*Defined in `rust/miniproto/src/tl.rs:1027-1029`*

Encodes Python `tl_encode_string(value)` as UTF-8 TL bytes.

#### Arguments

- `py`: Attached interpreter token used to allocate the result.
- `value`: Its UTF-8 encoding must contain at most `2**24 - 1` bytes.
