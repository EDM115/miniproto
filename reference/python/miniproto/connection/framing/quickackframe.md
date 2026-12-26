# miniproto.connection.framing.QuickAckFrame

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/quickackframe/

## `miniproto.connection.framing.QuickAckFrame`

```python
QuickAckFrame(token: int) -> None
```

A transport-level quick acknowledgement emitted by Telegram.

**Parameters:**

- **token** (<code>int</code>) – The opaque acknowledgement token correlated by the sender with a
requested encrypted packet acknowledgement. It does not indicate an
RPC result or successful MTProto message processing.
