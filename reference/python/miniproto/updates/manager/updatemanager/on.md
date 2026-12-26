# miniproto.updates.manager.UpdateManager.on()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/updates/manager/updatemanager/on/

## `miniproto.updates.manager.UpdateManager.on()`

```python
on(update_type: type[UpdateT], handler: UpdateHandler[UpdateT] | None = None) -> UpdateHandler[UpdateT] | Callable[[UpdateHandler[UpdateT]], UpdateHandler[UpdateT]]
```

Register a handler directly or return a decorator for one update subtype.

**Parameters:**

- **update_type** (<code>type[UpdateT]</code>) – Normalized update subclass to match with `isinstance`.
- **handler** (<code>[UpdateHandler](https://edm115.github.io/miniproto/reference/python/miniproto/updates/manager/updatehandler.md)[UpdateT] | None</code>) – Optional synchronous or asynchronous callback.

**Returns:**

- <code>[UpdateHandler](https://edm115.github.io/miniproto/reference/python/miniproto/updates/manager/updatehandler.md)[UpdateT] | Callable[[[UpdateHandler](https://edm115.github.io/miniproto/reference/python/miniproto/updates/manager/updatehandler.md)[UpdateT]], [UpdateHandler](https://edm115.github.io/miniproto/reference/python/miniproto/updates/manager/updatehandler.md)[UpdateT]]</code> – The registered handler or a decorator that registers a supplied handler.
