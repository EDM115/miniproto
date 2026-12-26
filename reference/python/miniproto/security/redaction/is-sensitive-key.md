# miniproto.security.redaction.is_sensitive_key()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/security/redaction/is-sensitive-key/

## `miniproto.security.redaction.is_sensitive_key()`

```python
is_sensitive_key(key: object) -> bool
```

Return whether a mapping key is recognized as sensitive.

**Parameters:**

- **key** (<code>object</code>) – Arbitrary mapping key converted to text for normalization.

**Returns:**

- <code>bool</code> – `True` for known secret-bearing key names or compound variants.
