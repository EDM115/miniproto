# miniproto.mtproto.state.MTProtoState.validate_incoming()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/validate-incoming/

## `miniproto.mtproto.state.MTProtoState.validate_incoming()`

```python
validate_incoming(msg_id: int, *, session_id: int, now: float | None = None, provisional_time_offset: float | None = None, provisional_seen_msg_ids: Collection[int] = (), allow_duplicate: bool = False, check_time: bool = True) -> bool
```

Validate an incoming envelope before permanently recording it.

**Parameters:**

- **msg_id** (<code>int</code>) – Server-generated message ID to validate.
- **session_id** (<code>int</code>) – Envelope session ID, which must match this state.
- **now** (<code>float | None</code>) – Optional wall-clock time for deterministic validation.
- **provisional_time_offset** (<code>float | None</code>) – Optional transactional offset to use for time-window checks.
- **provisional_seen_msg_ids** (<code>Collection[int]</code>) – Additional IDs already staged in the current transaction.
- **check_time** (<code>bool</code>) – Enforce the timestamp window for ordinary messages.
- **allow_duplicate** (<code>bool</code>) – Return `False` for a retained ID after validating its other envelope fields.

**Returns:**

- <code>bool</code> – `True` for a fresh ID or `False` for an explicitly allowed retained duplicate.

**Raises:**

- <code>[ProtocolValidationError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/protocolvalidationerror.md)</code> – If session, parity, duplicate, replay-window or trusted time checks fail.
