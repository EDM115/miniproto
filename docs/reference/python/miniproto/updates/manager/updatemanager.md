---
title: "miniproto.updates.manager.UpdateManager"
description: "Process Telegram updates into public events while persisting recovery state."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.updates.manager.UpdateManager"
source_path: "src/miniproto/updates/manager.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/updates/manager.py#L239"
aliases: ["miniproto.updates.UpdateManager"]
module: "miniproto.updates.manager"
---

## `miniproto.updates.manager.UpdateManager`

```python
UpdateManager(config: ClientConfig, storage: SessionStorage, invoke: UpdateInvoker) -> None
```

Process Telegram updates into public events while persisting recovery state.

**Parameters:**

- **config** (<code>[ClientConfig](/reference/python/miniproto/config/clientconfig/)</code>) – Client configuration defining queue capacities, overflow policy and duplicate-window size.
- **storage** (<code>[SessionStorage](/reference/python/miniproto/session/storage/sessionstorage/)</code>) – Session storage used to load and atomically persist update cursors and discovered entities.
- **invoke** (<code>[UpdateInvoker](/reference/python/miniproto/updates/manager/updateinvoker/)</code>) – Async raw-RPC invoker used for `updates.getState` and difference recovery.

**Attributes:**

- **on_config_change** (<code>Callable[[object], None] | None</code>) – Optional synchronous client hook for accepted `updateConfig` and `updateDcOptions` notifications.
- **on_business_connection** (<code>Callable[[object], None] | None</code>) – Optional synchronous client hook receiving each committed bot business connection in update order.
- **on_raw_update** (<code>Callable[[object], None] | None</code>) – Optional synchronous client hook receiving a decoded event payload before delivery to subscribers.
- **on_delivery_report** (<code>Callable[[object, tuple[int, ...]], None] | None</code>) – Optional synchronous client hook for Telegram Gateway delivery reports. It receives a raw destination peer and the tuple of newly received message IDs to report for that peer. The client schedules the RPC outside the update lock.

<details class="lifecycle" open markdown="1">
<summary>Lifecycle</summary>

`start` restores state and launches a raw-update drainer. `stop` cancels that drainer and leaves the public queue open. A waiting `iter_updates` consumer stays blocked until cancellation or a future event.

</details>

<details class="persistence" open markdown="1">
<summary>Persistence</summary>

Raw processing serializes cursor, entity and duplicate changes under a state lock, then persists them before queueing public events or calling handlers. Multi-page recovery saves intermediate cursors before requesting the next page. If a later page fails, already committed events remain eligible for delivery. Delivery can fail after persistence, so cursor state cannot prove that an application handled an update.

</details>

Initialize bounded raw/public queues and uninitialized persistent cursor state.

**Parameters:**

- **config** (<code>[ClientConfig](/reference/python/miniproto/config/clientconfig/)</code>) – Client queue capacities, overflow policy and duplicate-window settings.
- **storage** (<code>[SessionStorage](/reference/python/miniproto/session/storage/sessionstorage/)</code>) – Session storage used to load and atomically persist cursor state.
- **invoke** (<code>[UpdateInvoker](/reference/python/miniproto/updates/manager/updateinvoker/)</code>) – Async raw-RPC callable used for state and difference recovery.

## Public members

- [`start()`](/reference/python/miniproto/updates/manager/updatemanager/start/) — Restore persistent state and start draining queued raw updates.
- [`stop()`](/reference/python/miniproto/updates/manager/updatemanager/stop/) — Cancel and await the raw-update drainer without closing either queue.
- [`wait_stopped()`](/reference/python/miniproto/updates/manager/updatemanager/wait-stopped/) — Wait for the current drainer to stop, propagating its processing failure
- [`feed_raw_update()`](/reference/python/miniproto/updates/manager/updatemanager/feed-raw-update/) — Offer a raw Telegram update to the bounded background-processing queue.
- [`handle_raw_update()`](/reference/python/miniproto/updates/manager/updatemanager/handle-raw-update/) — Process one raw update inline, persist its state, then emit its public events.
- [`emit_update()`](/reference/python/miniproto/updates/manager/updatemanager/emit-update/) — Offer a normalized update to consumers, then invoke matching handlers sequentially.
- [`iter_updates()`](/reference/python/miniproto/updates/manager/updatemanager/iter-updates/) — Yield normalized public updates from the FIFO queue until the consumer is cancelled.
- [`on()`](/reference/python/miniproto/updates/manager/updatemanager/on/) — Register a handler directly or return a decorator for one update subtype.
- [`sync_state()`](/reference/python/miniproto/updates/manager/updatemanager/sync-state/) — Fetch Telegram's current global update state and persist it atomically.
