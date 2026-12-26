# miniproto.mtproto.codec.MsgResendReq

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/msgresendreq/

## `miniproto.mtproto.codec.MsgResendReq`

```python
MsgResendReq(msg_ids: tuple[int, ...]) -> None
```

MTProto `msg_resend_req` body requesting retransmission of message IDs.

**Attributes:**

- **msg_ids** (<code>tuple[int, ...]</code>) – Message IDs requested for retransmission.
