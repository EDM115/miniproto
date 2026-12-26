# miniproto.security.redaction.redact_value()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/security/redaction/redact-value/

## `miniproto.security.redaction.redact_value()`

```python
redact_value(value: object) -> str
```

Replace a value with the fixed redaction marker.

**Parameters:**

- **value** (<code>object</code>) – Value deliberately ignored so secrets never reach output.

**Returns:**

- <code>str</code> – The constant `"[redacted]"` marker.
