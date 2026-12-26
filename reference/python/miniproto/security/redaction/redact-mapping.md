# miniproto.security.redaction.redact_mapping()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/security/redaction/redact-mapping/

## `miniproto.security.redaction.redact_mapping()`

```python
redact_mapping(data: Mapping[Any, Any]) -> dict[str, Any]
```

Return a recursively sanitized copy of a mapping.

**Parameters:**

- **data** (<code>Mapping[Any, Any]</code>) – Mapping whose keys and nested values may contain credentials.

**Returns:**

- <code>dict[str, Any]</code> – A string-keyed mapping with recognized sensitive values replaced.
