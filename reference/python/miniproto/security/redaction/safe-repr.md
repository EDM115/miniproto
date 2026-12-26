# miniproto.security.redaction.safe_repr()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/security/redaction/safe-repr/

## `miniproto.security.redaction.safe_repr()`

```python
safe_repr(value: object) -> str
```

Return a representation after recursively redacting supported secret shapes.

**Parameters:**

- **value** (<code>object</code>) – Arbitrary value intended for diagnostic output.

**Returns:**

- <code>str</code> – The representation after redacting supported shapes. Other objects retain their own `repr`, unrecognized text and field names may still contain secrets.
