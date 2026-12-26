---
title: "miniproto.updates.manager.UpdateManager.on"
description: "Register a handler directly or return a decorator for one update subtype."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.updates.manager.UpdateManager.on"
source_path: "src/miniproto/updates/manager.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/updates/manager.py#L915"
aliases: ["miniproto.updates.UpdateManager.on"]
module: "miniproto.updates.manager"
---

## `miniproto.updates.manager.UpdateManager.on()`

```python
on(update_type: type[UpdateT], handler: UpdateHandler[UpdateT] | None = None) -> UpdateHandler[UpdateT] | Callable[[UpdateHandler[UpdateT]], UpdateHandler[UpdateT]]
```

Register a handler directly or return a decorator for one update subtype.

**Parameters:**

- **update_type** (<code>type[UpdateT]</code>) – Normalized update subclass to match with `isinstance`.
- **handler** (<code>[UpdateHandler](/reference/python/miniproto/updates/manager/updatehandler/)[UpdateT] | None</code>) – Optional synchronous or asynchronous callback.

**Returns:**

- <code>[UpdateHandler](/reference/python/miniproto/updates/manager/updatehandler/)[UpdateT] | Callable[[[UpdateHandler](/reference/python/miniproto/updates/manager/updatehandler/)[UpdateT]], [UpdateHandler](/reference/python/miniproto/updates/manager/updatehandler/)[UpdateT]]</code> – The registered handler or a decorator that registers a supplied handler.
