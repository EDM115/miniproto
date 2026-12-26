---
title: "miniproto.connection.transport.TransportError"
description: "Raised when an MTProto transport cannot complete an operation."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.connection.transport.TransportError"
source_path: "src/miniproto/connection/transport.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/transport.py#L29"
aliases: ["miniproto.connection.TransportError"]
module: "miniproto.connection.transport"
---

## `miniproto.connection.transport.TransportError`

```python
TransportError(*args: object, code: int | None = None) -> None
```

Bases: <code>ConnectionError</code>

Raised when an MTProto transport cannot complete an operation.

**Attributes:**

- **code** – Absolute Telegram transport error code for a framed error, or `None` for a local failure.

Preserve the connection error arguments and any server-supplied code

**Parameters:**

- `*args` (<code>object</code>) – Connection error arguments forwarded to the base exception.
- **code** (<code>int | None</code>) – Positive Telegram transport status, or None for a local transport failure.
