# miniproto.messages.message_from_raw()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/messages/message-from-raw/

## `miniproto.messages.message_from_raw()`

```python
message_from_raw(raw: types.Message, *, fallback_peer: Peer) -> Message
```

Convert a raw Telegram message using `fallback_peer` for unknown peer forms.

**Parameters:**

- **raw** (<code>Message</code>) – Concrete Telegram message object.
- **fallback_peer** (<code>[Peer](https://edm115.github.io/miniproto/reference/python/miniproto/types/peer.md)</code>) – Destination peer retained when raw peer form is unknown or richer.
