# miniproto.mtproto.state.MTProtoState.requeue_acks()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/requeue-acks/

## `miniproto.mtproto.state.MTProtoState.requeue_acks()`

```python
requeue_acks(msg_ids: tuple[int, ...]) -> None
```

Restore acknowledgement IDs after an unsent batch fails.

**Parameters:**

- **msg_ids** (<code>tuple[int, ...]</code>) – IDs to queue unless already pending.
