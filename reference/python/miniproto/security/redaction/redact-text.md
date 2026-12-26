# miniproto.security.redaction.redact_text()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/security/redaction/redact-text/

## `miniproto.security.redaction.redact_text()`

```python
redact_text(text: str) -> str
```

Mask recognized `key=value` and `key: value` secrets in text.

**Parameters:**

- **text** (<code>str</code>) – Text that may contain supported sensitive assignments.

**Returns:**

- <code>str</code> – Text with matched values replaced by the redaction marker.
