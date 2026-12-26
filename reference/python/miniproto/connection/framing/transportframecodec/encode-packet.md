# miniproto.connection.framing.TransportFrameCodec.encode_packet()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/transportframecodec/encode-packet/

## `miniproto.connection.framing.TransportFrameCodec.encode_packet()`

```python
encode_packet(payload: bytes, *, quick_ack: bool = False) -> bytes
```

Frame a bounded payload, optionally marking it for a quick ACK.

**Parameters:**

- **payload** (<code>bytes</code>) – Unframed MTProto packet bytes to place on the wire.
- **quick_ack** (<code>bool</code>) – Whether to set the mode-specific quick-ACK request flag.
