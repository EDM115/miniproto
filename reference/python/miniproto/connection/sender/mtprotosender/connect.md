# miniproto.connection.sender.MTProtoSender.connect()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/sender/mtprotosender/connect/

## `miniproto.connection.sender.MTProtoSender.connect()`

```python
connect() -> None
```

Open the transport and start owned receive and keepalive tasks.

Concurrent calls serialize on a lock; a call made while already healthy
is a no-op. A stored fatal receive-loop error is raised once and cleared
before a new connection is attempted.

**Raises:**

- <code>BaseException</code> – A remembered fatal receive-loop failure or any error
raised while opening the configured transport.
