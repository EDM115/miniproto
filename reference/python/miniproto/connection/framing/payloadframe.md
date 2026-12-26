# miniproto.connection.framing.PayloadFrame

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/payloadframe/

## `miniproto.connection.framing.PayloadFrame`

```python
PayloadFrame(payload: bytes, quick_ack_requested: bool = False) -> None
```

A decoded MTProto transport payload.

**Parameters:**

- **payload** (<code>bytes</code>) – Complete MTProto packet bytes with transport framing removed.
- **quick_ack_requested** (<code>bool</code>) – Whether a server-side decoder observed the peer's
request for a transport-level quick acknowledgement.
