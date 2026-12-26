# miniproto.connection.framing.NativeFrameCodec.feed_transport_data()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/nativeframecodec/feed-transport-data/

## `miniproto.connection.framing.NativeFrameCodec.feed_transport_data()`

```python
feed_transport_data(data: bytes | bytearray | memoryview) -> tuple[bytes | QuickAckFrame | TransportErrorFrame, ...]
```

Decode native client-side transport events without payload wrappers.

**Parameters:**

- **data** (<code>bytes | bytearray | memoryview</code>) – Client-side transport bytes that may end in an incomplete
frame.

**Raises:**

- <code>[ProtocolValidationError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/protocolvalidationerror.md)</code> – If the backend rejects invalid inbound framing under the
same rules as the Python codec.
