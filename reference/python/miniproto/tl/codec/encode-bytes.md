# miniproto.tl.codec.encode_bytes()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/encode-bytes/

## `miniproto.tl.codec.encode_bytes()`

```python
encode_bytes(value: bytes | bytearray | memoryview) -> bytes
```

Encode TL's length-prefixed, padded byte-string value.

**Parameters:**

- **value** (<code>bytes | bytearray | memoryview</code>) – Raw byte value.

**Returns:**

- <code>bytes</code> – TL byte-string encoding including its length and padding.
