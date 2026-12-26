# miniproto.connection.framing.PythonFrameCodec.feed_data()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/pythonframecodec/feed-data/

## `miniproto.connection.framing.PythonFrameCodec.feed_data()`

```python
feed_data(data: bytes | bytearray | memoryview) -> tuple[FrameEvent, ...]
```

Consume an arbitrary transport fragment and drain complete events.

Incomplete trailing bytes remain buffered for the next call, so callers
may pass ordinary socket-read fragments without preserving boundaries.

**Parameters:**

- **data** (<code>bytes | bytearray | memoryview</code>) – Newly received wire bytes.

**Returns:**

- <code>[FrameEvent](https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/frameevent.md)</code> – Every complete payload, quick-ACK or transport-error event decoded
- <code>...</code> – from the accumulated input, in wire order.

**Raises:**

- <code>[ProtocolValidationError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/protocolvalidationerror.md)</code> – If an inbound header or frame is malformed or exceeds the configured size bound.
