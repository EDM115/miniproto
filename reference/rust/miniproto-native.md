# miniproto_native

Source: https://edm115.github.io/miniproto/reference/rust/miniproto-native/

## Provenance

- Rust visibility: `public`
- Source: [`rust/miniproto/src/lib.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/lib.rs#L1)
- Python exposure: Not evidenced by static PyO3 attributes.

## Documented items

- [`miniproto_native::crypto`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto.md)
- [`miniproto_native::mtproto`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/mtproto.md)
- [`miniproto_native::tl`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl.md)
- [`miniproto_native::transport`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/transport.md)

Bundled PyO3 acceleration module for [`miniproto`](https://pypi.org/project/miniproto/).

Python imports this crate as `miniproto._native` for cryptography, encrypted MTProto envelopes, selected TL codecs and TCP framing. Python wrappers select these functions or their fallbacks per operation.

## Modules

- [`crypto`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto.md) — Registers cryptographic Python callables.
- `generated_tl` — Generated TL constructor metadata and field specifications.
- [`mtproto`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/mtproto.md) — Registers encrypted MTProto message-envelope callables.
- [`tl`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/tl.md) — Registers primitive and generated fast-path TL codec callables.
- [`transport`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/transport.md) — Registers TCP transport framing callables and the stateful codec class.

## Functions

### `_native()`

```rust
fn _native(m: &Bound<'_, pyo3::types::PyModule>) -> PyResult<()>
```

*Defined in `rust/miniproto/src/lib.rs:29-35`*

Initializes Python module `miniproto._native`.

`gil_used = false` declares support for free-threaded Python. Python-object access still requires an attached thread, which holds the GIL on GIL-enabled builds. Selected exports detach for native work. Registration errors propagate as Python exceptions.

#### Arguments

- `m`: The newly-created `miniproto._native` Python module receiving the registered exports.
