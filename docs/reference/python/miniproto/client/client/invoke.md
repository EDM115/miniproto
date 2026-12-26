---
title: "miniproto.client.Client.invoke"
description: "Invoke a low-level Telegram request on the appropriate datacenter."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.client.Client.invoke"
source_path: "src/miniproto/client.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/client.py#L2159"
aliases: ["miniproto.Client.invoke"]
module: "miniproto.client"
---

## `miniproto.client.Client.invoke()`

```python
invoke(raw_request: object, *, request_timeout: float | None = None, flood_sleep_threshold: int | None = None, retry: bool | None = None, refresh_file_references: bool = True, quick_ack: bool = False, quick_ack_callback: Callable[[QuickAckReceipt], None] | None = None) -> object
```

Invoke a low-level Telegram request on the appropriate datacenter.

Default replay permits known read requests and selected writes deduplicated by `random_id`. `messages.getBotCallbackAnswer` is excluded because it triggers a bot callback.

**Parameters:**

- **raw_request** (<code>object</code>) – Generated TL request object to send.
- **request_timeout** (<code>float | None</code>) – Timeout for each sender request attempt, defaulting to `ClientConfig.request_timeout`. Repeated attempts and flood-wait sleeps can exceed this duration in total.
- **flood_sleep_threshold** (<code>int | None</code>) – Maximum flood-wait seconds to sleep. `None` inherits configuration, whose default disables sleeping, `0` surfaces positive waits.
- **retry** (<code>bool | None</code>) – `None` uses the request's retry-safety classification, `True` permits replay, `False` suppresses ambiguous transport replay and transient-error retries. Server-rejected flood waits and datacenter migrations can still retry.
- **refresh_file_references** (<code>bool</code>) – On an explicit file-reference rejection, renew the indicated attachment using this login's known sources. Plain calls only, once per rejected position within the request retry limit. Disabled by `retry=False` and for calls authorizing paid delivery.
- **quick_ack** (<code>bool</code>) – Request a quick acknowledgement from transports that support it.
- **quick_ack_callback** (<code>Callable[[[QuickAckReceipt](/reference/python/miniproto/connection/sender/quickackreceipt/)], None] | None</code>) – Optional callback invoked at most once with that acknowledgement. Supplying it also requests quick acknowledgement delivery. A receipt confirms transport acceptance, not RPC completion.

**Returns:**

- <code>object</code> – The decoded raw Telegram response.

**Raises:**

- <code>ConnectionError</code> – If the client is not connected.
- <code>[FloodWait](/reference/python/miniproto/errors/floodwait/)</code> – If a remembered or server flood wait is not slept.
- <code>[RpcError](/reference/python/miniproto/errors/rpcerror/)</code> – For Telegram RPC failures, including classified variants.
- <code>[RequestTimeout](/reference/python/miniproto/errors/requesttimeout/)</code> – If a connected sender's request times out and eligible retries are exhausted.
- <code>[ClientDisconnected](/reference/python/miniproto/errors/clientdisconnected/)</code> – If a transport failure leaves the client or sender disconnected after retries.
- <code>[AmbiguousRpcResult](/reference/python/miniproto/errors/ambiguousrpcresult/)</code> – If a transport failure leaves a non-replayable request's execution uncertain.
- <code>[PendingRpcLimitExceeded](/reference/python/miniproto/errors/pendingrpclimitexceeded/)</code> – Immediately when this sender already has `max_pending_rpcs` requests in flight.
- <code>[DatacenterMigration](/reference/python/miniproto/errors/datacentermigration/)</code> – For a raw file request that requires another DC. The high-level media API follows these redirects.

<details class="lifecycle" open markdown="1">
<summary>Lifecycle</summary>

Phone, network and user migrations can update the main session and retry even when `retry=False`. Statistics requests follow a server redirect once on a separate authorized connection. Requests wrapped in `invokeWithBusinessConnection` use the connection's advertised DC without moving the bot login. Dedicated media lanes route file migrations. RPC-result decompression uses `config.transport.max_payload_size` as its output bound.

</details>
