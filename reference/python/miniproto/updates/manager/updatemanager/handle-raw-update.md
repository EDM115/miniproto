# miniproto.updates.manager.UpdateManager.handle_raw_update()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/updates/manager/updatemanager/handle-raw-update/

## `miniproto.updates.manager.UpdateManager.handle_raw_update()`

```python
handle_raw_update(raw_update: object) -> None
```

Process one raw update inline, persist its state, then emit its public events.

Gap recovery and cursor mutation use the manager's state lock. Recovered events are date-ordered within a difference response. Independent input calls have no global delivery-order guarantee.

**Parameters:**

- **raw_update** (<code>object</code>) – Decoded Telegram update or update-container object to process.

**Raises:**

- <code>Exception</code> – Propagates storage, RPC, gap-recovery, queue and handler failures.
