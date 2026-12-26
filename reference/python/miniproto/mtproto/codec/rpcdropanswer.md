# miniproto.mtproto.codec.RpcDropAnswer

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/rpcdropanswer/

## `miniproto.mtproto.codec.RpcDropAnswer`

```python
RpcDropAnswer(req_msg_id: int) -> None
```

Request cancellation of delivery of an earlier RPC response.

**Attributes:**

- **req_msg_id** (<code>int</code>) – Original query's message ID.
