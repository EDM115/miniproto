# miniproto.connection.sender.MTProtoSender.send()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/sender/mtprotosender/send/

## `miniproto.connection.sender.MTProtoSender.send()`

```python
send(body: bytes | object, *, content_related: bool = True) -> int
```

Send a one-way encrypted message and return its MTProto message ID.

**Parameters:**

- **body** (<code>bytes | object</code>) – Encoded bytes or serializable TL body to encrypt and send.
- **content_related** (<code>bool</code>) – Whether sequence allocation marks the message as content-related. Defaults to `True`. Acknowledgments and containers always use an even sequence.

**Returns:**

- <code>int</code> – The allocated message ID after the packet is accepted by the local
- <code>int</code> – transport write path.

**Raises:**

- <code>[TransportError](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transporterror.md)</code> – If connection or send/recovery fails.
- <code>ValueError</code> – The message is invalid on this transport, in this session or with the requested content bit.

<details class="notes" open markdown="1">
<summary>Notes</summary>

This does not create a result future. To retry a failed write once, the sender wraps the original message in a fresh container.

</details>
