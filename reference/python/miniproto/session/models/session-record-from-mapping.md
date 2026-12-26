# miniproto.session.models.session_record_from_mapping()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/models/session-record-from-mapping/

## `miniproto.session.models.session_record_from_mapping()`

```python
session_record_from_mapping(data: Mapping[str, Any]) -> SessionRecord
```

Construct a validated record from a decoded canonical mapping.

**Parameters:**

- **data** (<code>Mapping[str, Any]</code>) – Canonical session mapping decoded from storage.

**Raises:**

- <code>KeyError</code> – If required nested fields are missing.
- <code>TypeError</code> – If nested mappings or byte fields have invalid shapes.
- <code>ValueError</code> – If model validation or peer-kind conversion fails.
