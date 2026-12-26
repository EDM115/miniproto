# miniproto.updates.manager.UpdateManager.emit_update()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/updates/manager/updatemanager/emit-update/

## `miniproto.updates.manager.UpdateManager.emit_update()`

```python
emit_update(update: Update) -> None
```

Offer a normalized update to consumers, then invoke matching handlers sequentially.

Registered handlers without an active iterator receive updates without retaining iterator copies. Otherwise public-queue admission precedes handlers, and a rejected item is not passed to handlers. Matching registered types are visited in registration-mapping order and each handler is awaited before the next one when it returns an awaitable.

**Parameters:**

- **update** (<code>[Update](https://edm115.github.io/miniproto/reference/python/miniproto/types/update.md)</code>) – Normalized public update to queue and dispatch.

**Raises:**

- <code>QueueFull</code> – If the public queue is full and policy is `"raise"`.
- <code>Exception</code> – Propagates a matching handler failure.
