# miniproto.updates.state.UpdateCursor.with_duplicate_keys()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/updates/state/updatecursor/with-duplicate-keys/

## `miniproto.updates.state.UpdateCursor.with_duplicate_keys()`

```python
with_duplicate_keys(duplicate_keys: Iterable[str]) -> UpdateCursor
```

Return a cursor with the supplied persisted duplicate-key sequence.

**Parameters:**

- **duplicate_keys** (<code>Iterable[str]</code>) – Recent update identity keys to persist in order.
