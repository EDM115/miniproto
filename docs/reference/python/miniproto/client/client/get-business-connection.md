---
title: "miniproto.client.Client.get_business_connection"
description: "Return a bot's current business connection, including rights, disabled state and target DC."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.client.Client.get_business_connection"
source_path: "src/miniproto/client.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/client.py#L2145"
aliases: ["miniproto.Client.get_business_connection"]
module: "miniproto.client"
---

## `miniproto.client.Client.get_business_connection()`

```python
get_business_connection(connection_id: str) -> types.BotBusinessConnection
```

Return a bot's current business connection, including rights, disabled state and target DC.

Connections are cached for this login. The client requests unknown IDs once and applies subsequent changes from Telegram updates. A disabled descriptor can be inspected but cannot be used to send a request.

**Parameters:**

- **connection_id** (<code>str</code>) – Opaque business connection ID from a bot update.

**Raises:**

- <code>ConnectionError</code> – If the client is disconnected or the login changes during lookup.
- <code>[RpcError](/reference/python/miniproto/errors/rpcerror/)</code> – If Telegram rejects the lookup or omits the requested descriptor.
