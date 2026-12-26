# miniproto.mtproto.codec.RpcAnswerDropped

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/rpcanswerdropped/

## `miniproto.mtproto.codec.RpcAnswerDropped`

```python
RpcAnswerDropped(msg_id: int, seq_no: int, byte_count: int) -> None
```

An RPC response removed from the server's outgoing queue.

**Attributes:**

- **msg_id** (<code>int</code>) – Message ID of the dropped response.
- **seq_no** (<code>int</code>) – Sequence number of the dropped response.
- **byte_count** (<code>int</code>) – Serialized size of the dropped response.
