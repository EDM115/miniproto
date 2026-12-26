# miniproto.connection.transport.read_exactly_bounded()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/read-exactly-bounded/

## `miniproto.connection.transport.read_exactly_bounded()`

```python
read_exactly_bounded(reader: asyncio.StreamReader, length: int, max_payload_size: int) -> bytes
```

Read an exact bounded frame body from an asyncio stream.

**Raises:**

- <code>[TransportError](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transporterror.md)</code> – If `length` is negative or exceeds the configured
maximum before attempting allocation or a stream read.
- <code>IncompleteReadError</code> – If EOF arrives before the requested bytes.

**Parameters:**

- **reader** (<code>StreamReader</code>) – Stream reader positioned at the requested frame body.
- **length** (<code>int</code>) – Exact number of bytes to read after bounds validation.
- **max_payload_size** (<code>int</code>) – Largest permitted frame body before any stream read.
