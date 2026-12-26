# miniproto.connection.framing.NativeFrameCodec.encode_packet()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/nativeframecodec/encode-packet/

## `miniproto.connection.framing.NativeFrameCodec.encode_packet()`

```python
encode_packet(payload: bytes, *, quick_ack: bool = False) -> bytes
```

Return native-encoded framing, normalizing validation errors.

**Parameters:**

- **payload** (<code>bytes</code>) – Unframed MTProto packet bytes to encode.
- **quick_ack** (<code>bool</code>) – Whether to request a mode-supported quick ACK.

**Raises:**

- <code>[TransportError](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transporterror.md)</code> – If the backend rejects the same payload/framing
validity rules as the Python codec.
