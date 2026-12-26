# miniproto.session.models.session_record_to_mapping()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/models/session-record-to-mapping/

## `miniproto.session.models.session_record_to_mapping()`

```python
session_record_to_mapping(record: SessionRecord) -> dict[str, Any]
```

Serialize a typed record to the canonical storage-compatible mapping.

**Parameters:**

- **record** (<code>[SessionRecord](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/sessionrecord.md)</code>) – Validated immutable session state.

**Returns:**

- <code>dict[str, Any]</code> – A new mapping retaining bytes and datetimes for storage encoding.
