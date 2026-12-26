# miniproto.crypto.native.native_available()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/native-available/

## `miniproto.crypto.native.native_available()`

```python
native_available() -> bool
```

Report whether a complete bundled Rust backend was selected.

**Returns:**

- <code>bool</code> – `True` when the selected extension reports native support and exposes the required baseline symbols. Individual operations may still use the fallback.

This reports import-time selection. Optional session-crypto symbols are checked separately.
