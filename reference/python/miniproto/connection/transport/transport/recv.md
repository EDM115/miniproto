# miniproto.connection.transport.Transport.recv()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transport/recv/

## `miniproto.connection.transport.Transport.recv()`

```python
recv() -> bytes | QuickAckFrame
```

Return the next payload or quick acknowledgement in wire order.

One task must own receiving: `asyncio.StreamReader` rejects concurrent
reads on the same stream, so implementations cannot safely multiplex
simultaneous `recv` calls.
