# miniproto.auth.dc.dc_options_from_raw()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/dc/dc-options-from-raw/

## `miniproto.auth.dc.dc_options_from_raw()`

```python
dc_options_from_raw(raw_options: Iterable[RawDCOption]) -> tuple[DCOption, ...]
```

Convert raw Telegram DC options to immutable session-model options.

**Parameters:**

- **raw_options** (<code>Iterable[RawDCOption]</code>) – Decoded Telegram configuration options.

**Returns:**

- <code>tuple[[DCOption](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/dcoption.md), ...]</code> – Equivalent session options with optional raw flags normalized to booleans.
