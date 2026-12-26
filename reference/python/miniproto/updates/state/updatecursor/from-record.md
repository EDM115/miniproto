# miniproto.updates.state.UpdateCursor.from_record()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/updates/state/updatecursor/from-record/

## `miniproto.updates.state.UpdateCursor.from_record()`

```python
from_record(record: SessionRecord, *, duplicate_window: int = DEFAULT_DUPLICATE_WINDOW) -> UpdateCursor
```

Build a cursor from persisted session state and bounded update metadata.

**Parameters:**

- **record** (<code>[SessionRecord](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/sessionrecord.md)</code>) – Session record containing update state, peer cache and metadata.
- **duplicate_window** (<code>int</code>) – Maximum recent duplicate keys to restore.

**Returns:**

- <code>[UpdateCursor](https://edm115.github.io/miniproto/reference/python/miniproto/updates/state/updatecursor.md)</code> – A cursor containing global state, channel cursors, cached entities and the newest retained keys.
