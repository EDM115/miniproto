---
title: "miniproto.connection.sender.PendingRequest"
description: "Internal state retained for one unresolved request and its resend aliases."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.connection.sender.PendingRequest"
source_path: "src/miniproto/connection/sender.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/sender.py#L93"
aliases: ["miniproto.connection.PendingRequest"]
module: "miniproto.connection.sender"
---

## `miniproto.connection.sender.PendingRequest`

```python
PendingRequest(body: bytes | object, content_related: bool, future: asyncio.Future[object], retry_safe: bool = False, attempts: int = 0, transport: Transport | None = None, aliases: set[int] = set(), quick_ack: bool = False, quick_ack_callback: Callable[[QuickAckReceipt], None] | None = None, quick_ack_received: bool = False, quick_ack_waiters: list[QuickAckWaiter] = list(), expected_pong_ping_id: int | None = None, initialization_ids: set[int] = set(), sent_items: dict[int, MessageContainerItem] = dict()) -> None
```

Internal state retained for one unresolved request and its resend aliases.

**Parameters:**

- **body** (<code>bytes | object</code>) – Original encoded or serializable request body.
- **content_related** (<code>bool</code>) – Whether MTProto sequence allocation marks it as content.
- **future** (<code>Future[object]</code>) – Future completed with the RPC result or terminal exception.
- **retry_safe** (<code>bool</code>) – Whether transport loss may resend this request automatically.
- **attempts** (<code>int</code>) – Number of encrypted send attempts already made.
- **transport** (<code>[Transport](/reference/python/miniproto/connection/transport/transport/) | None</code>) – Transport used for the latest attempt.
- **aliases** (<code>set[int]</code>) – Message IDs that currently map to this request after retries.
- **initialization_ids** (<code>set[int]</code>) – Request IDs carrying initialization on the current transport.
- **sent_items** (<code>dict[int, [MessageContainerItem](/reference/python/miniproto/mtproto/codec/messagecontaineritem/)]</code>) – Message bodies and sequence numbers available for an explicit resend.
- **quick_ack** (<code>bool</code>) – Whether the latest attempts request transport-level quick ACKs.
- **quick_ack_callback** (<code>Callable[[[QuickAckReceipt](/reference/python/miniproto/connection/sender/quickackreceipt/)], None] | None</code>) – Optional synchronous callback for the first receipt.
- **quick_ack_received** (<code>bool</code>) – Whether a non-stale receipt was already delivered.
- **quick_ack_waiters** (<code>list[QuickAckWaiter]</code>) – Registered receipt correlations awaiting removal.
- **expected_pong_ping_id** (<code>int | None</code>) – Ping identifier that a correlated Pong must echo,
or `None` when this is not a ping request.
