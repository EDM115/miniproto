---
title: "miniproto.client.Client.on"
description: "Register an update handler directly or return a decorator for that handler type."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.client.Client.on"
source_path: "src/miniproto/client.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/client.py#L2697"
aliases: ["miniproto.Client.on"]
module: "miniproto.client"
---

## `miniproto.client.Client.on()`

```python
on(update_type: type[UpdateT], handler: UpdateHandler[UpdateT] | None = None) -> UpdateHandler[UpdateT] | Callable[[UpdateHandler[UpdateT]], UpdateHandler[UpdateT]]
```

Register an update handler directly or return a decorator for that handler type.

Handlers match with `isinstance` and run sequentially. Callback-only delivery retains no iterator copies. With an active iterator, public-queue admission precedes handlers and `drop_newest` overflow skips their delivery. Background handler failures are logged. With explicit `"raise"` policy they stop processing and propagate through `wait_for_updates`, subsequent raw intake and disconnect.

**Parameters:**

- **update_type** (<code>type[[UpdateT](/reference/python/miniproto/client/updatet/)]</code>) – Normalized update subclass accepted by the handler.
- **handler** (<code>[UpdateHandler](/reference/python/miniproto/updates/manager/updatehandler/)[[UpdateT](/reference/python/miniproto/client/updatet/)] | None</code>) – Optional handler. When omitted, the returned callable decorates one.

**Returns:**

- <code>[UpdateHandler](/reference/python/miniproto/updates/manager/updatehandler/)[[UpdateT](/reference/python/miniproto/client/updatet/)] | Callable[[[UpdateHandler](/reference/python/miniproto/updates/manager/updatehandler/)[[UpdateT](/reference/python/miniproto/client/updatet/)]], [UpdateHandler](/reference/python/miniproto/updates/manager/updatehandler/)[[UpdateT](/reference/python/miniproto/client/updatet/)]]</code> – The registered handler or a decorator that registers it.
