---
title: "miniproto_native::tl::tl_fast_decode_record"
description: "Decode a generated record into a fresh object using its prebound frozen slot setters."
generated: true
editUrl: false
language: "rust"
kind: "function"
qualified_name: "miniproto_native::tl::tl_fast_decode_record"
source_path: "rust/miniproto/src/tl.rs"
source_url: "https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/tl.rs#L276"
aliases: ["miniproto._native.tl_fast_decode_record"]
python_visible: true
---

## Provenance

- Rust visibility: `restricted`
- Source: [`rust/miniproto/src/tl.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/tl.rs#L276)
- Python exposure: `miniproto._native.tl_fast_decode_record` (confirmed from adjacent PyO3 attributes)

## Signature

```rust
fn tl_fast_decode_record(constructor_id: u32, data: &[u8], slots: &_, new: &_, offset: i128, boxed: bool, complete: bool) -> _
```

## Arguments

- `constructor_id`: Reviewed wire identifier of the exact generated class.
- `data`: Immutable TL wire bytes.
- `slots`: Generated owner class and tuple of slot setters in wire order.
- `new`: Python's `object.__new__` for a fresh data instance.
- `offset`: Byte index of the first constructor or field.
- `boxed`: Whether the input contains a constructor identifier.
- `complete`: Reject trailing bytes and return only the instance instead of an instance/offset pair.

### `tl_fast_decode_record()`

```rust
fn tl_fast_decode_record<'py>(constructor_id: u32, data: &[u8], slots: &Bound<'py, pyo3::types::PyTuple>, new: &Bound<'py, PyAny>, offset: i128, boxed: bool, complete: bool) -> PyResult<Option<Bound<'py, PyAny>>>
```

*Defined in `rust/miniproto/src/tl.rs:276-320`*

Decode a generated record into a fresh object using its prebound frozen slot setters.

Schema-level token conversion stays with the tuple decoder. This entry point accepts only
records whose fields can be assigned directly, without Python-side transformations.

#### Arguments

- `constructor_id`: Reviewed wire identifier of the exact generated class.
- `data`: Immutable TL wire bytes.
- `slots`: Generated owner class and tuple of slot setters in wire order.
- `new`: Python's `object.__new__` for a fresh data instance.
- `offset`: Byte index of the first constructor or field.
- `boxed`: Whether the input contains a constructor identifier.
- `complete`: Reject trailing bytes and return only the instance instead of an instance/offset pair.
