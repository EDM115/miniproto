# miniproto.mtproto.codec.GzipPacked.unpack()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/gzippacked/unpack/

## `miniproto.mtproto.codec.GzipPacked.unpack()`

```python
unpack(*, max_output_size: int = DEFAULT_GZIP_MAX_OUTPUT_SIZE, max_input_size: int = DEFAULT_GZIP_MAX_INPUT_SIZE, max_members: int = DEFAULT_GZIP_MAX_MEMBERS) -> bytes
```

Decompress valid gzip members under input, output and member bounds.

**Parameters:**

- **max_output_size** (<code>int</code>) – Maximum combined decompressed bytes, defaulting to 16 MiB.
- **max_input_size** (<code>int</code>) – Maximum compressed bytes including padding, defaulting to 32 MiB.
- **max_members** (<code>int</code>) – Maximum concatenated members including empty members, defaulting to 1024.

**Returns:**

- <code>bytes</code> – Uncompressed message-body bytes.

**Raises:**

- <code>ValueError</code> – If a bound is not positive.
- <code>[ProtocolValidationError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/protocolvalidationerror.md)</code> – If gzip data is invalid, truncated or exceeds a bound.
