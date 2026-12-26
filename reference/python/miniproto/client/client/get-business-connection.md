# miniproto.client.Client.get_business_connection()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/client/client/get-business-connection/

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
- <code>[RpcError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/rpcerror.md)</code> – If Telegram rejects the lookup or omits the requested descriptor.
