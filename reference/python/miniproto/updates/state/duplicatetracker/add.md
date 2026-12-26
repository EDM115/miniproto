# miniproto.updates.state.DuplicateTracker.add()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/updates/state/duplicatetracker/add/

## `miniproto.updates.state.DuplicateTracker.add()`

```python
add(key: str) -> None
```

Remember a new key, evicting the oldest retained key when the window is full.

**Parameters:**

- **key** (<code>str</code>) – Raw update identity key to retain.
