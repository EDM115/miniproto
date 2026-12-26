# miniproto.tl.codec.encode_string()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/encode-string/

## `miniproto.tl.codec.encode_string()`

```python
encode_string(value: str) -> bytes
```

UTF-8 encode a string as a TL byte string.

**Parameters:**

- **value** (<code>str</code>) – Text to encode.

**Returns:**

- <code>bytes</code> – Length-prefixed, padded TL string bytes.
