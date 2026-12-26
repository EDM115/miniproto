# miniproto.connection.transport.raise_transport_error_frame()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/raise-transport-error-frame/

## `miniproto.connection.transport.raise_transport_error_frame()`

```python
raise_transport_error_frame(code: int) -> None
```

Raise the domain exception corresponding to a negative transport code.

Code 429 becomes :class:`~miniproto.errors.TransportFlood`. Other codes become :class:`TransportError` with the absolute protocol value in `code`.

**Parameters:**

- **code** (<code>int</code>) – Signed integer carried by a decoded transport error frame.
