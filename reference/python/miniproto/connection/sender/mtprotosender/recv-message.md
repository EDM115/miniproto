# miniproto.connection.sender.MTProtoSender.recv_message()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/sender/mtprotosender/recv-message/

## `miniproto.connection.sender.MTProtoSender.recv_message()`

```python
recv_message() -> DecodedEncryptedMessage
```

Wait for the next unsolicited validated encrypted message.

**Returns:**

- <code>[DecodedEncryptedMessage](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/decodedencryptedmessage.md)</code> – A message not consumed as an RPC result or MTProto service update. Application bodies have already been decompressed.

<details class="notes" open markdown="1">
<summary>Notes</summary>

The queue has the configured bounded capacity. On overflow, the
receive loop discards the oldest unsolicited message.

</details>

**Raises:**

- <code>[TransportClosed](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transportclosed.md)</code> – Explicit disconnection stopped the receive queue.
