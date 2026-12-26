# miniproto.mtproto.codec.MsgsAllInfo

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/msgsallinfo/

## `miniproto.mtproto.codec.MsgsAllInfo`

```python
MsgsAllInfo(msg_ids: tuple[int, ...], info: bytes) -> None
```

Unsolicited status bytes for previously sent messages.

**Parameters:**

- **msg_ids** (<code>tuple[int, ...]</code>) – Message identifiers in peer-reported order.
- **info** (<code>bytes</code>) – One receipt status byte for each message.
