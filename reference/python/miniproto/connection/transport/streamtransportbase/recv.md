# miniproto.connection.transport.StreamTransportBase.recv()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/streamtransportbase/recv/

## `miniproto.connection.transport.StreamTransportBase.recv()`

```python
recv() -> bytes | QuickAckFrame
```

Read and decode the next payload or quick-ACK event.

**Returns:**

- <code>bytes | [QuickAckFrame](https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/quickackframe.md)</code> – The next complete unframed MTProto payload or a quick-ACK receipt.
- <code>bytes | [QuickAckFrame](https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/quickackframe.md)</code> – Negative transport frames are raised as exceptions instead.

**Raises:**

- <code>[TransportClosed](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transportclosed.md)</code> – If disconnected or the peer closes the stream.
- <code>[TransportTimeout](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transporttimeout.md)</code> – If an outstanding read sees no activity before
`read_timeout`; idle transports with no pending read do not
time out.
- <code>[TransportFlood](https://edm115.github.io/miniproto/reference/python/miniproto/errors/transportflood.md)</code> – If Telegram sends transport error 429.
- <code>[ProtocolValidationError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/protocolvalidationerror.md)</code> – If the frame codec rejects malformed or oversized inbound framing.
- <code>[TransportError](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transporterror.md)</code> – If another transport error frame arrives or a custom reader returns an oversized payload.

<details class="notes" open markdown="1">
<summary>Notes</summary>

This is a single-reader operation. Do not await it concurrently with
another `recv`, `read_event` or `read_packet` on this stream;
`asyncio.StreamReader` raises on concurrent reads.

</details>
