# miniproto.connection.transport.TransportError

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transporterror/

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
