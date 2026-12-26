# miniproto.mtproto.codec.MsgDetailedInfo

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/msgdetailedinfo/

## `miniproto.mtproto.codec.MsgDetailedInfo`

```python
MsgDetailedInfo(answer_msg_id: int, byte_count: int, status: int, msg_id: int | None = None) -> None
```

A server answer the client may need to request again.

**Parameters:**

- **answer_msg_id** (<code>int</code>) – Server message identifier for the missing answer.
- **byte_count** (<code>int</code>) – Serialized answer size in bytes.
- **status** (<code>int</code>) – Status flags supplied by the server.
- **msg_id** (<code>int | None</code>) – Original client request identifier when the answer belongs to a request.
