# miniproto.mtproto.state.MTProtoState.commit_incoming()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/commit-incoming/

## `miniproto.mtproto.state.MTProtoState.commit_incoming()`

```python
commit_incoming(msg_id: int, *, content_related: bool = True, now: float | None = None) -> None
```

Permanently record an already validated incoming message.

**Parameters:**

- **msg_id** (<code>int</code>) – Validated server message ID.
- **content_related** (<code>bool</code>) – Queue an acknowledgement when `True` (the default).
- **now** (<code>float | None</code>) – Optional wall-clock time used when initially trusting the server clock.
