---
title: "miniproto.connection.transport.StreamTransportBase.recv"
description: "Read and decode the next payload or quick-ACK event."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.connection.transport.StreamTransportBase.recv"
source_path: "src/miniproto/connection/transport.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/transport.py#L632"
module: "miniproto.connection.transport"
---

## `miniproto.connection.transport.StreamTransportBase.recv()`

```python
recv() -> bytes | QuickAckFrame
```

Read and decode the next payload or quick-ACK event.

**Returns:**

- <code>bytes | [QuickAckFrame](/reference/python/miniproto/connection/framing/quickackframe/)</code> – The next complete unframed MTProto payload or a quick-ACK receipt.
- <code>bytes | [QuickAckFrame](/reference/python/miniproto/connection/framing/quickackframe/)</code> – Negative transport frames are raised as exceptions instead.

**Raises:**

- <code>[TransportClosed](/reference/python/miniproto/connection/transport/transportclosed/)</code> – If disconnected or the peer closes the stream.
- <code>[TransportTimeout](/reference/python/miniproto/connection/transport/transporttimeout/)</code> – If an outstanding read sees no activity before
`read_timeout`; idle transports with no pending read do not
time out.
- <code>[TransportFlood](/reference/python/miniproto/errors/transportflood/)</code> – If Telegram sends transport error 429.
- <code>[ProtocolValidationError](/reference/python/miniproto/errors/protocolvalidationerror/)</code> – If the frame codec rejects malformed or oversized inbound framing.
- <code>[TransportError](/reference/python/miniproto/connection/transport/transporterror/)</code> – If another transport error frame arrives or a custom reader returns an oversized payload.

<details class="notes" open markdown="1">
<summary>Notes</summary>

This is a single-reader operation. Do not await it concurrently with
another `recv`, `read_event` or `read_packet` on this stream;
`asyncio.StreamReader` raises on concurrent reads.

</details>
