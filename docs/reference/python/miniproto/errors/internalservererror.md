---
title: "miniproto.errors.InternalServerError"
description: "Classified server failure eligible for retry-safe request retries, normally a 5xx RPC code."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.errors.InternalServerError"
source_path: "src/miniproto/errors.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/errors.py#L296"
aliases: ["miniproto.InternalServerError"]
module: "miniproto.errors"
---

## `miniproto.errors.InternalServerError`

```python
InternalServerError(message: str = 'internal server error', *, code: int | None = 500, request: object | None = None, context: Mapping[str, Any] | None = None) -> None
```

Bases: <code>[RpcError](/reference/python/miniproto/errors/rpcerror/)</code>

Classified server failure eligible for retry-safe request retries, normally a 5xx RPC code.

Create a server error while preserving an explicit server code.

**Parameters:**

- **message** (<code>str</code>) – Telegram server-failure text.
- **code** (<code>int | None</code>) – Optional RPC code, defaulting to 500.
- **request** (<code>object | None</code>) – Optional request associated with the server failure.
- **context** (<code>Mapping[str, Any] | None</code>) – Optional secret-safe diagnostic metadata.
