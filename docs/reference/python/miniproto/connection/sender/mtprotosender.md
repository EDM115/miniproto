---
title: "miniproto.connection.sender.MTProtoSender"
description: "Manage a concurrent encrypted MTProto session over a reconnecting transport."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.connection.sender.MTProtoSender"
source_path: "src/miniproto/connection/sender.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/sender.py#L381"
aliases: ["miniproto.connection.MTProtoSender"]
module: "miniproto.connection.sender"
---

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

- **endpoint** (<code>[ConnectionEndpoint](/reference/python/miniproto/connection/transport/connectionendpoint/)</code>) – Remote MTProto destination.
- **transport_config** (<code>[TransportConfig](/reference/python/miniproto/config/transportconfig/)</code>) – Transport framing, deadline and reconnect bounds.
- **state** (<code>[MTProtoState](/reference/python/miniproto/mtproto/state/mtprotostate/)</code>) – Mutable authorization/session state used to encrypt, validate,
sequence, acknowledge and persist MTProto messages.
- **connector** (<code>[StreamConnector](/reference/python/miniproto/connection/transport/streamconnector/) | None</code>) – Optional stream factory passed to every transport open.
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

- [`connect()`](/reference/python/miniproto/connection/sender/mtprotosender/connect/) — Open the transport and start owned receive and keepalive tasks.
- [`disconnect()`](/reference/python/miniproto/connection/sender/mtprotosender/disconnect/) — Stop background tasks, close the transport and fail unresolved requests.
- [`take_fatal_error()`](/reference/python/miniproto/connection/sender/mtprotosender/take-fatal-error/) — Return and clear the most recent fatal receive-loop exception, if any.
- [`bind_temp_auth_key()`](/reference/python/miniproto/connection/sender/mtprotosender/bind-temp-auth-key/) — Bind this sender's temporary authorization key and require a successful Telegram reply.
- [`request()`](/reference/python/miniproto/connection/sender/mtprotosender/request/) — Send one RPC and await its decoded result with safe retry controls.
- [`send()`](/reference/python/miniproto/connection/sender/mtprotosender/send/) — Send a one-way encrypted message and return its MTProto message ID.
- [`ping()`](/reference/python/miniproto/connection/sender/mtprotosender/ping/) — Send a retry-safe `ping_delay_disconnect` and require its `Pong`.
- [`recv_message()`](/reference/python/miniproto/connection/sender/mtprotosender/recv-message/) — Wait for the next unsolicited validated encrypted message.
- [`acked()`](/reference/python/miniproto/connection/sender/mtprotosender/acked/) — Return whether a retained explicit acknowledgment or reply confirms `msg_id`.
- [`flush_acks()`](/reference/python/miniproto/connection/sender/mtprotosender/flush-acks/) — Send currently queued acknowledgements or return `None` when empty.
