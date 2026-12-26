# miniproto.messages.messages_from_history_result()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/messages/messages-from-history-result/

## `miniproto.messages.messages_from_history_result()`

```python
messages_from_history_result(result: object, *, fallback_peer: Peer) -> tuple[Message, ...]
```

Convert only concrete raw messages from a history result in source order.

**Parameters:**

- **result** (<code>object</code>) – Raw history response with an optional `messages` sequence.
- **fallback_peer** (<code>[Peer](https://edm115.github.io/miniproto/reference/python/miniproto/types/peer.md)</code>) – Peer used for unknown raw peer representations.
