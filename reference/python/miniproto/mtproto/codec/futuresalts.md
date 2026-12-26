# miniproto.mtproto.codec.FutureSalts

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/futuresalts/

## `miniproto.mtproto.codec.FutureSalts`

```python
FutureSalts(req_msg_id: int, now: int, salts: tuple[FutureSalt, ...]) -> None
```

Server reply to get_future_salts, correlated by the request message ID.

**Parameters:**

- **req_msg_id** (<code>int</code>) – Client message identifier of the original request.
- **now** (<code>int</code>) – Server Unix timestamp.
- **salts** (<code>tuple[[FutureSalt](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/futuresalt.md), ...]</code>) – Salts and their validity intervals.
