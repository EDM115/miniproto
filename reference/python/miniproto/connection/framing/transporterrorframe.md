# miniproto.connection.framing.TransportErrorFrame

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/transporterrorframe/

## `miniproto.connection.framing.TransportErrorFrame`

```python
TransportErrorFrame(code: int) -> None
```

A negative MTProto transport error code decoded from a frame.

**Parameters:**

- **code** (<code>int</code>) – Signed protocol error code. The transport converts this to a
domain exception before exposing a received payload to callers.
