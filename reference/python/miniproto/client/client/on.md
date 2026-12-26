# miniproto.client.Client.on()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/client/client/on/

## `miniproto.client.Client.on()`

```python
on(update_type: type[UpdateT], handler: UpdateHandler[UpdateT] | None = None) -> UpdateHandler[UpdateT] | Callable[[UpdateHandler[UpdateT]], UpdateHandler[UpdateT]]
```

Register an update handler directly or return a decorator for that handler type.

Handlers match with `isinstance` and run sequentially. Callback-only delivery retains no iterator copies. With an active iterator, public-queue admission precedes handlers and `drop_newest` overflow skips their delivery. Background handler failures are logged. With explicit `"raise"` policy they stop processing and propagate through `wait_for_updates`, subsequent raw intake and disconnect.

**Parameters:**

- **update_type** (<code>type[[UpdateT](https://edm115.github.io/miniproto/reference/python/miniproto/client/updatet.md)]</code>) – Normalized update subclass accepted by the handler.
- **handler** (<code>[UpdateHandler](https://edm115.github.io/miniproto/reference/python/miniproto/updates/manager/updatehandler.md)[[UpdateT](https://edm115.github.io/miniproto/reference/python/miniproto/client/updatet.md)] | None</code>) – Optional handler. When omitted, the returned callable decorates one.

**Returns:**

- <code>[UpdateHandler](https://edm115.github.io/miniproto/reference/python/miniproto/updates/manager/updatehandler.md)[[UpdateT](https://edm115.github.io/miniproto/reference/python/miniproto/client/updatet.md)] | Callable[[[UpdateHandler](https://edm115.github.io/miniproto/reference/python/miniproto/updates/manager/updatehandler.md)[[UpdateT](https://edm115.github.io/miniproto/reference/python/miniproto/client/updatet.md)]], [UpdateHandler](https://edm115.github.io/miniproto/reference/python/miniproto/updates/manager/updatehandler.md)[[UpdateT](https://edm115.github.io/miniproto/reference/python/miniproto/client/updatet.md)]]</code> – The registered handler or a decorator that registers it.
