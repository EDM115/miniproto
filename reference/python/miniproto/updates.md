# miniproto.updates

Source: https://edm115.github.io/miniproto/reference/python/miniproto/updates/

## `miniproto.updates`

Update-stream management, persistent cursors, duplicate tracking and handler registration.

## Types and constants

- [`UpdateHandler`](https://edm115.github.io/miniproto/reference/python/miniproto/updates/manager/updatehandler.md) — Public attribute `miniproto.updates.manager.UpdateHandler`.
- [`UpdateInvoker`](https://edm115.github.io/miniproto/reference/python/miniproto/updates/manager/updateinvoker.md) — Public attribute `miniproto.updates.manager.UpdateInvoker`.
- [`UpdateQueueOverflowPolicy`](https://edm115.github.io/miniproto/reference/python/miniproto/config/updatequeueoverflowpolicy.md) — Public attribute `miniproto.config.UpdateQueueOverflowPolicy`.

## Classes

- [`UpdateManager`](https://edm115.github.io/miniproto/reference/python/miniproto/updates/manager/updatemanager.md) — Process Telegram updates into public events while persisting recovery state.
- [`DuplicateTracker`](https://edm115.github.io/miniproto/reference/python/miniproto/updates/state/duplicatetracker.md) — Bounded insertion-ordered set for duplicate suppression across persisted update state.
- [`EntityReference`](https://edm115.github.io/miniproto/reference/python/miniproto/updates/state/entityreference.md) — Persistent, normalized peer data learned while processing updates.
- [`UpdateCursor`](https://edm115.github.io/miniproto/reference/python/miniproto/updates/state/updatecursor.md) — Immutable global and per-channel update state persisted in a session record.
