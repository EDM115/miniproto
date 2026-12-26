# miniproto.types.Message

Source: https://edm115.github.io/miniproto/reference/python/miniproto/types/message/

## `miniproto.types.Message`

```python
Message(id: int, peer: Peer, text: str, date: datetime, media: Media | None = None, entities: tuple[object, ...] = (), raw: object | None = None) -> None
```

Normalized Telegram message returned by high-level messaging helpers.

**Attributes:**

- **id** (<code>int</code>) – Telegram message identifier within `peer`.
- **peer** (<code>[Peer](https://edm115.github.io/miniproto/reference/python/miniproto/types/peer.md)</code>) – Conversation containing the message.
- **text** (<code>str</code>) – Parsed message text.
- **date** (<code>datetime</code>) – Telegram timestamp.
- **media** (<code>[Media](https://edm115.github.io/miniproto/reference/python/miniproto/types/media.md) | None</code>) – Normalized attachment from a Telegram message or update, when supported.
- **entities** (<code>tuple[object, ...]</code>) – Telegram formatting entities with UTF-16 offsets.
- **raw** (<code>object | None</code>) – Optional underlying TL message.
