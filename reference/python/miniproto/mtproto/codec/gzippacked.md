# miniproto.mtproto.codec.GzipPacked

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/gzippacked/

## `miniproto.mtproto.codec.GzipPacked`

```python
GzipPacked(packed_data: ByteBuffer) -> None
```

MTProto `gzip_packed` service body holding compressed message bytes.

**Attributes:**

- **packed_data** (<code>ByteBuffer</code>) – Gzip-compressed message-body bytes.

## Public members

- [`unpack()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/gzippacked/unpack.md) — Decompress valid gzip members under input, output and member bounds.
