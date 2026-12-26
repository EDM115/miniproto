# miniproto.connection.transport.StreamTransportBase.send()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/streamtransportbase/send/

## `miniproto.connection.transport.StreamTransportBase.send()`

```python
send(payload: bytes, *, quick_ack: bool = False) -> None
```

Frame and write one MTProto packet.

**Parameters:**

- **payload** (<code>bytes</code>) – Unframed packet bytes no larger than `max_payload_size`.
- **quick_ack** (<code>bool</code>) – Request Telegram's early transport acknowledgement when
the selected framing mode supports it; it does not wait for one.

**Raises:**

- <code>[TransportClosed](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transportclosed.md)</code> – If the transport is disconnected or closing.
- <code>[TransportTimeout](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transporttimeout.md)</code> – If write backpressure does not drain before
`write_timeout`.
- <code>[TransportError](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transporterror.md)</code> – If the payload is oversized or stream I/O fails.
