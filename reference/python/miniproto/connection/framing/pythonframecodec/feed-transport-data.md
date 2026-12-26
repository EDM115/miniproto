# miniproto.connection.framing.PythonFrameCodec.feed_transport_data()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/pythonframecodec/feed-transport-data/

## `miniproto.connection.framing.PythonFrameCodec.feed_transport_data()`

```python
feed_transport_data(data: bytes | bytearray | memoryview) -> tuple[bytes | QuickAckFrame | TransportErrorFrame, ...]
```

Decode client events without allocating a wrapper around every payload

**Parameters:**

- **data** (<code>bytes | bytearray | memoryview</code>) – Incoming wire bytes, possibly ending mid-frame.
