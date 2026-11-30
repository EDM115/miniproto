---
title: "miniproto.updates.manager.UpdateManager"
description: "Process Telegram updates into public events while persisting recovery state."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.updates.manager.UpdateManager"
source_path: "src/miniproto/updates/manager.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/updates/manager.py#L85"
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

<details class="lifecycle" open markdown="1">
<summary>Lifecycle</summary>

`start` restores state and launches a raw-update drainer. `stop` cancels that drainer and leaves the public queue open. A waiting `iter_updates` consumer stays blocked until cancellation or a future event.

</details>

<details class="persistence" open markdown="1">
<summary>Persistence</summary>

Raw processing serializes cursor, entity and duplicate changes under a state lock, then persists them before queueing public events or calling handlers. Delivery can fail after persistence, so cursor state cannot prove that an application handled an update.

</details>

Initialize bounded raw/public queues and uninitialized persistent cursor state.

**Parameters:**

- **config** (<code>[ClientConfig](/reference/python/miniproto/config/clientconfig/)</code>) – Client queue capacities, overflow policy and duplicate-window settings.
- **storage** (<code>[SessionStorage](/reference/python/miniproto/session/storage/sessionstorage/)</code>) – Session storage used to load and atomically persist cursor state.
- **invoke** (<code>[UpdateInvoker](/reference/python/miniproto/updates/manager/updateinvoker/)</code>) – Async raw-RPC callable used for state and difference recovery.
