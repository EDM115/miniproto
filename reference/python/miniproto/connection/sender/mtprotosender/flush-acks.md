# miniproto.connection.sender.MTProtoSender.flush_acks()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/sender/mtprotosender/flush-acks/

## `miniproto.connection.sender.MTProtoSender.flush_acks()`

```python
flush_acks() -> int | None
```

Send currently queued acknowledgements or return `None` when empty.

**Returns:**

- <code>int | None</code> – The outgoing acknowledgement message ID or `None` if there were
- <code>int | None</code> – no pending acknowledgements to flush.

**Raises:**

- <code>BaseException</code> – Any send failure after restoring popped
acknowledgements to the state queue.
