# miniproto.connection.framing.TransportFrameCodec.feed_data()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/transportframecodec/feed-data/

## `miniproto.connection.framing.TransportFrameCodec.feed_data()`

```python
feed_data(data: bytes | bytearray | memoryview) -> tuple[FrameEvent, ...]
```

Consume a byte fragment and return every complete decoded event.

**Parameters:**

- **data** (<code>bytes | bytearray | memoryview</code>) – Newly received transport bytes, which may end mid-frame.
