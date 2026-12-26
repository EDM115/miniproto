# miniproto.connection.transport.Transport.send()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transport/send/

## `miniproto.connection.transport.Transport.send()`

```python
send(payload: bytes, *, quick_ack: bool = False) -> None
```

Frame and send a payload, optionally requesting a quick acknowledgement.

**Parameters:**

- **payload** (<code>bytes</code>) – Unframed bounded MTProto packet bytes to transmit.
- **quick_ack** (<code>bool</code>) – Whether to request a transport quick ACK for this packet.
