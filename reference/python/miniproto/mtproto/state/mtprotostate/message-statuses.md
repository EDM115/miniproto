# miniproto.mtproto.state.MTProtoState.message_statuses()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/message-statuses/

## `miniproto.mtproto.state.MTProtoState.message_statuses()`

```python
message_statuses(msg_ids: tuple[int, ...]) -> bytes
```

Describe received IDs and unknown IDs relative to the bounded receive window.

**Parameters:**

- **msg_ids** (<code>tuple[int, ...]</code>) – IDs in the order required by a `msgs_state_info` reply.

**Returns:**

- <code>bytes</code> – One status byte per ID: unknown below the window (1), missing within it (2), above it (3), or received (4) with acknowledged (8) and no-ack-required (16) flags when known. An empty receive window returns 1 for every queried ID.
