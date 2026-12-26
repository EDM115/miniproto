# miniproto.connection.sender.MTProtoSender.disconnect()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/sender/mtprotosender/disconnect/

## `miniproto.connection.sender.MTProtoSender.disconnect()`

```python
disconnect() -> None
```

Stop background tasks, close the transport and fail unresolved requests.

This is the terminal lifecycle action for this connection instance until
a later :meth:`connect` call. Pending request futures receive
:class:`TransportClosed`; cancellation of owned tasks is awaited.
