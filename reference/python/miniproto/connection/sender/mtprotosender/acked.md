# miniproto.connection.sender.MTProtoSender.acked()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/sender/mtprotosender/acked/

## `miniproto.connection.sender.MTProtoSender.acked()`

```python
acked(msg_id: int) -> bool
```

Return whether a retained explicit acknowledgment or reply confirms `msg_id`.

**Parameters:**

- **msg_id** (<code>int</code>) – Outgoing MTProto message ID to look up in received ACKs.
