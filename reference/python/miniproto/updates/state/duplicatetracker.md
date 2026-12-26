# miniproto.updates.state.DuplicateTracker

Source: https://edm115.github.io/miniproto/reference/python/miniproto/updates/state/duplicatetracker/

## `miniproto.updates.state.DuplicateTracker`

```python
DuplicateTracker(keys: Iterable[str] = (), *, max_size: int = DEFAULT_DUPLICATE_WINDOW) -> None
```

Bounded insertion-ordered set for duplicate suppression across persisted update state.

**Parameters:**

- **keys** (<code>Iterable[str]</code>) – Existing keys restored from session metadata.
- **max_size** (<code>int</code>) – Positive maximum number of keys retained, defaulting to 2048.

**Raises:**

- <code>ValueError</code> – If `max_size` is not positive.

Restore optional keys while retaining only the most recent `max_size` distinct values.

**Parameters:**

- **keys** (<code>Iterable[str]</code>) – Existing persisted duplicate keys to restore.
- **max_size** (<code>int</code>) – Positive maximum count retained in the duplicate window.

## Public members

- [`add()`](https://edm115.github.io/miniproto/reference/python/miniproto/updates/state/duplicatetracker/add.md) — Remember a new key, evicting the oldest retained key when the window is full.
- [`keys()`](https://edm115.github.io/miniproto/reference/python/miniproto/updates/state/duplicatetracker/keys.md) — Return retained keys from oldest to newest for session persistence.
