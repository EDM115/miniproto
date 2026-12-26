# miniproto.invoke.load_session_record()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/invoke/load-session-record/

## `miniproto.invoke.load_session_record()`

```python
load_session_record(payload: Mapping[str, Any] | None, default_dc_id: int) -> SessionRecord
```

Load current structured or legacy session data into a `SessionRecord`.

**Parameters:**

- **payload** (<code>Mapping[str, Any] | None</code>) – Stored session mapping or `None` for a new session.
- **default_dc_id** (<code>int</code>) – Fallback Telegram DC for empty or legacy mappings.

**Returns:**

- <code>[SessionRecord](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/sessionrecord.md)</code> – A normalized session record without mutating the supplied mapping.
