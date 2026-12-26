# miniproto.mtproto.state.MTProtoState.mark_acks_sent()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/mark-acks-sent/

## `miniproto.mtproto.state.MTProtoState.mark_acks_sent()`

```python
mark_acks_sent(msg_ids: tuple[int, ...], *, clear_pending: bool = False) -> None
```

Mark retained messages acknowledged only after their receipt reply was written.

**Parameters:**

- **msg_ids** (<code>tuple[int, ...]</code>) – IDs covered by a successfully sent acknowledgement or state reply.
- **clear_pending** (<code>bool</code>) – Remove IDs acknowledged by a state reply from the pending queue.
