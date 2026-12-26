# miniproto.mtproto.codec.RpcResult

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/rpcresult/

## `miniproto.mtproto.codec.RpcResult`

```python
RpcResult(req_msg_id: int, result: ByteBuffer | object) -> None
```

MTProto `rpc_result` body containing raw or decoded result data.

**Attributes:**

- **req_msg_id** (<code>int</code>) – Message ID of the corresponding RPC request.
- **result** (<code>ByteBuffer | object</code>) – Raw result bytes or a decoded result object.
