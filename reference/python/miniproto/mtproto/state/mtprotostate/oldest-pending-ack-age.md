# miniproto.mtproto.state.MTProtoState.oldest_pending_ack_age()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/oldest-pending-ack-age/

## `miniproto.mtproto.state.MTProtoState.oldest_pending_ack_age()`

```python
oldest_pending_ack_age(now: float | None = None) -> float
```

Return the age of the oldest queued acknowledgement.

**Parameters:**

- **now** (<code>float | None</code>) – Optional monotonic timestamp for deterministic measurement.

**Returns:**

- <code>float</code> – Nonnegative age in seconds or `0.0` when the queue is empty.
