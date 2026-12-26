# miniproto.connection.framing.PythonFrameCodec.encode_packet()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/pythonframecodec/encode-packet/

## `miniproto.connection.framing.PythonFrameCodec.encode_packet()`

```python
encode_packet(payload: bytes, *, quick_ack: bool = False) -> bytes
```

Return one complete framed packet.

**Parameters:**

- **payload** (<code>bytes</code>) – Unframed MTProto packet bytes, bounded by the configured
maximum.
- **quick_ack** (<code>bool</code>) – Set the protocol quick-ACK-request bit where the chosen
transport mode permits it.

**Returns:**

- <code>bytes</code> – Wire-ready framing bytes. Padded intermediate frames include zero to fifteen random transport-padding bytes. Each full frame consumes the next outbound TCP sequence number.

**Raises:**

- <code>[TransportError](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transporterror.md)</code> – If the payload is oversized or violates the mode's
alignment or encoding limits.
