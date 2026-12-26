# miniproto.mtproto.codec.MsgsStateInfo

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/msgsstateinfo/

## `miniproto.mtproto.codec.MsgsStateInfo`

```python
MsgsStateInfo(req_msg_id: int, info: bytes) -> None
```

MTProto `msgs_state_info` body answering a state request.

**Attributes:**

- **req_msg_id** (<code>int</code>) – Message ID of the corresponding state request.
- **info** (<code>bytes</code>) – Opaque state information bytes.
