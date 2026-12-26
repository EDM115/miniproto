# miniproto.file_id.is_file_id()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/file_id/is-file-id/

## `miniproto.file_id.is_file_id()`

```python
is_file_id(value: object) -> TypeGuard[str]
```

Return whether a value has the miniproto file-id prefix.

This checks the prefix only. Use `decode_file_id` to validate the payload.

**Parameters:**

- **value** (<code>object</code>) – Arbitrary candidate value.

**Returns:**

- <code>TypeGuard[str]</code> – `True` only for strings beginning with `mpf1_`.
