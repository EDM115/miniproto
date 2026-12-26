# miniproto.mtproto.codec.MessageContainerItem

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/messagecontaineritem/

## `miniproto.mtproto.codec.MessageContainerItem`

```python
MessageContainerItem(msg_id: int, seq_no: int, body: ByteBuffer | object) -> None
```

One message entry inside an MTProto message container.

**Attributes:**

- **msg_id** (<code>int</code>) – Contained MTProto message ID.
- **seq_no** (<code>int</code>) – Contained MTProto sequence number.
- **body** (<code>ByteBuffer | object</code>) – Raw or encodable contained message body.
