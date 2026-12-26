# miniproto.mtproto.state.MTProtoState.pop_pending_acks()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/pop-pending-acks/

## `miniproto.mtproto.state.MTProtoState.pop_pending_acks()`

```python
pop_pending_acks(*, limit: int | None = None) -> tuple[int, ...]
```

Remove the oldest queued acknowledgement IDs.

**Parameters:**

- **limit** (<code>int | None</code>) – Maximum IDs to remove; `None` (default) removes all queued IDs.

**Returns:**

- <code>tuple[int, ...]</code> – Removed IDs in acknowledgement order.
