# miniproto.updates.manager.UpdateManager.sync_state()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/updates/manager/updatemanager/sync-state/

## `miniproto.updates.manager.UpdateManager.sync_state()`

```python
sync_state(*, include_entities: bool = True) -> UpdateCursor
```

Fetch Telegram's current global update state and persist it atomically.

**Parameters:**

- **include_entities** (<code>bool</code>) – Include a detached snapshot of all persisted peers in the returned cursor. Disable when only the counters are needed.

**Returns:**

- <code>[UpdateCursor](https://edm115.github.io/miniproto/reference/python/miniproto/updates/state/updatecursor.md)</code> – The loaded cursor after replacing its global PTS, QTS, sequence and date fields.

**Raises:**

- <code>TypeError</code> – If `updates.getState` does not return `updates.State`.
- <code>Exception</code> – Propagates RPC and session-storage failures.
