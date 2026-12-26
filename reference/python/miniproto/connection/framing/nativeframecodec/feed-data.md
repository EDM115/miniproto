# miniproto.connection.framing.NativeFrameCodec.feed_data()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/nativeframecodec/feed-data/

## `miniproto.connection.framing.NativeFrameCodec.feed_data()`

```python
feed_data(data: bytes | bytearray | memoryview) -> tuple[FrameEvent, ...]
```

Decode native frame-pump events into the portable event types.

**Parameters:**

- **data** (<code>bytes | bytearray | memoryview</code>) – Transport bytes that may contain any number of partial frames.

**Raises:**

- <code>[ProtocolValidationError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/protocolvalidationerror.md)</code> – If the backend rejects invalid inbound framing under the
same rules as the Python codec.
- <code>RuntimeError</code> – If the backend emits an unknown event kind.
