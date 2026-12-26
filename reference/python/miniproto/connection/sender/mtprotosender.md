# miniproto.connection.sender.MTProtoSender

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/sender/mtprotosender/

## `miniproto.connection.sender.MTProtoSender`

```python
MTProtoSender(endpoint: ConnectionEndpoint, transport_config: TransportConfig, state: MTProtoState, *, connector: StreamConnector | None = None, reconnect_attempts: int = 3, ping_disconnect_delay: int = 75, ping_interval: float = DEFAULT_PING_INTERVAL, ack_flush_threshold: int = DEFAULT_ACK_FLUSH_THRESHOLD, ack_max_delay: float = DEFAULT_ACK_MAX_DELAY, max_pending_rpcs: int | None = None, incoming_queue_size: int = DEFAULT_INCOMING_QUEUE_SIZE, on_salt_change: Callable[[int], None] | None = None, reconnect_cooldown: float = DEFAULT_RECONNECT_COOLDOWN) -> None
```

Manage a concurrent encrypted MTProto session over a reconnecting transport.

One sender serializes message-ID/sequence assignment and transport writes
while supporting concurrent :meth:`request` callers. It owns its receive and
keepalive tasks after :meth:`connect`; callers must eventually
:meth:`disconnect`. On a routine transport loss it retries only explicitly
`retry_safe` requests and reports an ambiguous result for unsafe requests.

Configure a disconnected sender and its bounded background machinery.

**Parameters:**

- **endpoint** (<code>[ConnectionEndpoint](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/connectionendpoint.md)</code>) – Remote MTProto destination.
- **transport_config** (<code>[TransportConfig](https://edm115.github.io/miniproto/reference/python/miniproto/config/transportconfig.md)</code>) – Transport framing, deadline and reconnect bounds.
- **state** (<code>[MTProtoState](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate.md)</code>) – Mutable authorization/session state used to encrypt, validate,
sequence, acknowledge and persist MTProto messages.
- **connector** (<code>[StreamConnector](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/streamconnector.md) | None</code>) – Optional stream factory passed to every transport open.
- **reconnect_attempts** (<code>int</code>) – Maximum connection attempts per recovery cycle;
defaults to 3.
- **ping_disconnect_delay** (<code>int</code>) – Telegram disconnect timeout armed by pings;
defaults to 75 seconds.
- **ping_interval** (<code>float</code>) – Requested ping cadence in seconds, defaulting to 45. The sender aims for half the read deadline or 80% of the disconnect timer, whichever comes first, with a 0.05 second minimum.
- **ack_flush_threshold** (<code>int</code>) – Pending acknowledgements that trigger an eager
flush; clamped to at least 1 and defaults to 16.
- **ack_max_delay** (<code>float</code>) – Maximum age before the keepalive task flushes queued
acknowledgements; clamped to at least 0.05 s and defaults to 10.
- **max_pending_rpcs** (<code>int | None</code>) – Optional hard concurrent :meth:`request` limit.
- **incoming_queue_size** (<code>int</code>) – Bounded unsolicited-message queue capacity;
clamped to at least 1 and defaults to 256. Oldest items are
dropped when it is full.
- **on_salt_change** (<code>Callable[[int], None] | None</code>) – Optional synchronous callback invoked after an accepted salt update. Callback exceptions increment `sender.salt_callback_errors`.
- **reconnect_cooldown** (<code>float</code>) – Minimum paced delay after a young connection
dies; clamped to zero or greater and defaults to one second.

<details class="notes" open markdown="1">
<summary>Notes</summary>

Construction starts no tasks or network I/O. Methods share internal
connect/send locks, use this instance from one event loop. HTTP and HTTPS sessions manage one separate long poll after the first API write.

</details>

## Public members

- [`connect()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/sender/mtprotosender/connect.md) — Open the transport and start owned receive and keepalive tasks.
- [`disconnect()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/sender/mtprotosender/disconnect.md) — Stop background tasks, close the transport and fail unresolved requests.
- [`take_fatal_error()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/sender/mtprotosender/take-fatal-error.md) — Return and clear the most recent fatal receive-loop exception, if any.
- [`bind_temp_auth_key()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/sender/mtprotosender/bind-temp-auth-key.md) — Bind this sender's temporary authorization key and require a successful Telegram reply.
- [`request()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/sender/mtprotosender/request.md) — Send one RPC and await its decoded result with safe retry controls.
- [`send()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/sender/mtprotosender/send.md) — Send a one-way encrypted message and return its MTProto message ID.
- [`ping()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/sender/mtprotosender/ping.md) — Send a retry-safe `ping_delay_disconnect` and require its `Pong`.
- [`recv_message()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/sender/mtprotosender/recv-message.md) — Wait for the next unsolicited validated encrypted message.
- [`acked()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/sender/mtprotosender/acked.md) — Return whether a retained explicit acknowledgment or reply confirms `msg_id`.
- [`flush_acks()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/sender/mtprotosender/flush-acks.md) — Send currently queued acknowledgements or return `None` when empty.
