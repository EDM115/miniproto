---
title: "miniproto.errors.Forbidden"
description: "Classified Telegram permission failure with status code 403."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.errors.Forbidden"
source_path: "src/miniproto/errors.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/errors.py#L242"
aliases: ["miniproto.Forbidden"]
module: "miniproto.errors"
---

## `miniproto.errors.Forbidden`

```python
Forbidden(message: str = 'forbidden', *, request: object | None = None, context: Mapping[str, Any] | None = None) -> None
```

Bases: <code>[RpcError](/reference/python/miniproto/errors/rpcerror/)</code>

Classified Telegram permission failure with status code 403.

Create a forbidden error with optional request context.

**Parameters:**

- **message** (<code>str</code>) – Telegram permission-failure text.
- **request** (<code>object | None</code>) – Optional request associated with the failure.
- **context** (<code>Mapping[str, Any] | None</code>) – Optional secret-safe diagnostic metadata.
