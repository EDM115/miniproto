# miniproto.connection.framing.PythonFrameCodec

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/pythonframecodec/

## `miniproto.connection.framing.PythonFrameCodec`

```python
PythonFrameCodec(mode: TransportMode | str, *, max_payload_size: int, server_side: bool = False) -> None
```

Pure-Python incremental encoder/decoder for Telegram TCP transports.

Create an incremental codec for a TCP transport mode.

**Parameters:**

- **mode** (<code>[TransportMode](https://edm115.github.io/miniproto/reference/python/miniproto/config/transportmode.md) | str</code>) – `tcp_abridged`, `tcp_intermediate`, `tcp_padded_intermediate` or `tcp_full`.
- **max_payload_size** (<code>int</code>) – Maximum unframed MTProto payload size in bytes.
- **server_side** (<code>bool</code>) – Decode a peer quick-ACK request as a payload flag
rather than treating an incoming quick-ACK marker as a receipt.

**Raises:**

- <code>ValueError</code> – If the mode is unsupported or the size bound is not
positive.

## Public members

- [`encode_packet()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/pythonframecodec/encode-packet.md) — Return one complete framed packet.
- [`feed_data()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/pythonframecodec/feed-data.md) — Consume an arbitrary transport fragment and drain complete events.
- [`feed_transport_data()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/pythonframecodec/feed-transport-data.md) — Decode client events without allocating a wrapper around every payload
