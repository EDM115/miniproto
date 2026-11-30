---
title: "miniproto.types.Message"
description: "Normalized Telegram message returned by high-level messaging helpers."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.types.Message"
source_path: "src/miniproto/types.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/types.py#L105"
aliases: ["miniproto.Message"]
module: "miniproto.types"
---

## `miniproto.types.Message`

```python
Message(id: int, peer: Peer, text: str, date: datetime, media: Media | None = None, entities: tuple[object, ...] = (), raw: object | None = None) -> None
```

Normalized Telegram message returned by high-level messaging helpers.

**Attributes:**

- **id** (<code>int</code>) – Telegram message identifier within `peer`.
- **peer** (<code>[Peer](/reference/python/miniproto/types/peer/)</code>) – Conversation containing the message.
- **text** (<code>str</code>) – Parsed message text.
- **date** (<code>datetime</code>) – Telegram timestamp.
- **media** (<code>[Media](/reference/python/miniproto/types/media/) | None</code>) – Optional normalized attachment from messaging helpers. Pushed `NewMessage` updates retain the raw TL media object instead.
- **entities** (<code>tuple[object, ...]</code>) – Formatting entities from messaging helpers. Pushed-update conversion leaves this tuple empty.
- **raw** (<code>object | None</code>) – Optional underlying TL message.
