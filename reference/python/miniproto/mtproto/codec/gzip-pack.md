# miniproto.mtproto.codec.gzip_pack()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/gzip-pack/

## `miniproto.mtproto.codec.gzip_pack()`

```python
gzip_pack(body: ByteBuffer | object) -> GzipPacked
```

Compress an encodable MTProto body into a `gzip_packed` service object.

**Parameters:**

- **body** (<code>ByteBuffer | object</code>) – Raw or supported encodable body.

**Returns:**

- <code>[GzipPacked](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/gzippacked.md)</code> – Service object containing gzip-compressed body bytes.
