---
title: "miniproto.errors.RpcTimeout"
description: "Classified Telegram-side or transport RPC timeout, commonly code -503."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.errors.RpcTimeout"
source_path: "src/miniproto/errors.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/errors.py#L274"
aliases: ["miniproto.RpcTimeout"]
module: "miniproto.errors"
---

## `miniproto.errors.RpcTimeout`

```python
RpcTimeout(message: str = 'RPC timeout', *, code: int | None = -503, request: object | None = None, context: Mapping[str, Any] | None = None) -> None
```

Bases: <code>[RpcError](/reference/python/miniproto/errors/rpcerror/)</code>

Classified Telegram-side or transport RPC timeout, commonly code -503.

Create an RPC timeout while preserving an explicit server code.

**Parameters:**

- **message** (<code>str</code>) – Telegram or transport timeout explanation.
- **code** (<code>int | None</code>) – Optional RPC code, defaulting to the common `-503` timeout code.
- **request** (<code>object | None</code>) – Optional request associated with the timeout.
- **context** (<code>Mapping[str, Any] | None</code>) – Optional secret-safe diagnostic metadata.
