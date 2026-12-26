# miniproto.mtproto.state.MTProtoState

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/

## `miniproto.mtproto.state.MTProtoState`

```python
MTProtoState(auth_key: bytes, server_salt: int = 0, session_id: int = (lambda: secrets.randbits(64))(), time_offset: float = 0.0, duplicate_window: int = 8192, _last_msg_id: int = 0, _content_related_count: int = 0, _seen_msg_ids: dict[int, int] = dict(), _pending_acks: OrderedDict[int, float] = OrderedDict(), _time_trusted: bool = False) -> None
```

Track one authorization key's MTProto session, timing and acknowledgement state.

**Attributes:**

- **auth_key** (<code>bytes</code>) – Required 256-byte MTProto authorization key.
- **server_salt** (<code>int</code>) – Current masked 64-bit server salt, defaulting to `0`.
- **session_id** (<code>int</code>) – Current random 64-bit session ID.
- **time_offset** (<code>float</code>) – Server-time offset applied while allocating message IDs.
- **duplicate_window** (<code>int</code>) – Maximum retained incoming IDs, defaulting to `8192`.
- **_last_msg_id** (<code>int</code>) – Last locally allocated message ID used to preserve monotonicity.
- **_content_related_count** (<code>int</code>) – Count used to allocate content-related sequence numbers.
- **_seen_msg_ids** (<code>dict[int, int]</code>) – Retained incoming IDs and receipt-status bytes used for replay checks and status replies.
- **_pending_acks** (<code>OrderedDict[int, float]</code>) – Incoming content-related IDs awaiting acknowledgement.
- **_time_trusted** (<code>bool</code>) – Whether an accepted incoming ID has established server time.

## Public members

- [`reset_session()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/reset-session.md) — Start a fresh MTProto session while preserving the authorization key, clock and salt.
- [`next_msg_id()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/next-msg-id.md) — Allocate a strictly increasing client MTProto message ID.
- [`next_seq_no()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/next-seq-no.md) — Allocate the next MTProto sequence number.
- [`observe_server_msg_id()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/observe-server-msg-id.md) — Update the time offset from the timestamp carried by a server message ID.
- [`validate_incoming()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/validate-incoming.md) — Validate an incoming envelope before permanently recording it.
- [`commit_incoming()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/commit-incoming.md) — Permanently record an already validated incoming message.
- [`record_incoming()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/record-incoming.md) — Record a server message unless it is already known, without envelope validation.
- [`queue_ack()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/queue-ack.md) — Queue one message ID for a future `msgs_ack` body.
- [`has_received()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/has-received.md) — Return whether this session still has a receipt for the given server message.
- [`message_statuses()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/message-statuses.md) — Describe received IDs and unknown IDs relative to the bounded receive window.
- [`mark_acks_sent()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/mark-acks-sent.md) — Mark retained messages acknowledged only after their receipt reply was written.
- [`oldest_pending_ack_age()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/oldest-pending-ack-age.md) — Return the age of the oldest queued acknowledgement.
- [`pop_pending_acks()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/pop-pending-acks.md) — Remove the oldest queued acknowledgement IDs.
- [`requeue_acks()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/requeue-acks.md) — Restore acknowledgement IDs after an unsent batch fails.
- [`apply_server_salt()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/apply-server-salt.md) — Replace the current server salt after masking it to 64 bits.
- [`correct_time_offset_from_msg_id()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/correct-time-offset-from-msg-id.md) — Refresh the server-time offset and restart client message-ID monotonicity.
