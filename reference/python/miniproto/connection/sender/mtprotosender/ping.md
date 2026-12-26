# miniproto.connection.sender.MTProtoSender.ping()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/sender/mtprotosender/ping/

## `miniproto.connection.sender.MTProtoSender.ping()`

```python
ping() -> Pong
```

Send a retry-safe `ping_delay_disconnect` and require its `Pong`.

**Returns:**

- <code>[Pong](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/pong.md)</code> – Telegram's matching :class:`Pong`.

**Raises:**

- <code>[TransportError](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transporterror.md)</code> – If transport handling fails or the result is not `Pong`.
- <code>TimeoutError</code> – If the ping result does not arrive before `read_timeout`.
- <code>[ProtocolValidationError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/protocolvalidationerror.md)</code> – If inbound protocol validation fails.

<details class="notes" open markdown="1">
<summary>Notes</summary>

The keepalive task invokes this on its fixed cadence to prevent idle
read deadlines and refresh Telegram's ping-disconnect timer.

</details>
