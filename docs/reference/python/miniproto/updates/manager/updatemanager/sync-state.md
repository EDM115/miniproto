---
title: "miniproto.updates.manager.UpdateManager.sync_state"
description: "Fetch Telegram's current global update state and persist it atomically."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.updates.manager.UpdateManager.sync_state"
source_path: "src/miniproto/updates/manager.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/updates/manager.py#L941"
aliases: ["miniproto.updates.UpdateManager.sync_state"]
module: "miniproto.updates.manager"
---

## `miniproto.updates.manager.UpdateManager.sync_state()`

```python
sync_state(*, include_entities: bool = True) -> UpdateCursor
```

Fetch Telegram's current global update state and persist it atomically.

**Parameters:**

- **include_entities** (<code>bool</code>) – Include a detached snapshot of all persisted peers in the returned cursor. Disable when only the counters are needed.

**Returns:**

- <code>[UpdateCursor](/reference/python/miniproto/updates/state/updatecursor/)</code> – The loaded cursor after replacing its global PTS, QTS, sequence and date fields.

**Raises:**

- <code>TypeError</code> – If `updates.getState` does not return `updates.State`.
- <code>Exception</code> – Propagates RPC and session-storage failures.
