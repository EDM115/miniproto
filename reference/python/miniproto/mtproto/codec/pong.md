# miniproto.mtproto.codec.Pong

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/pong/

## `miniproto.mtproto.codec.Pong`

```python
Pong(msg_id: int, ping_id: int) -> None
```

MTProto `pong` response identifying the original ping request.

**Attributes:**

- **msg_id** (<code>int</code>) – Message ID of the ping request being answered.
- **ping_id** (<code>int</code>) – Caller-selected ID from the corresponding ping.
