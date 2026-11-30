---
title: "miniproto.messages.message_from_send_result"
description: "Normalize a send response, retaining supplied values when Telegram omits a message."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.messages.message_from_send_result"
source_path: "src/miniproto/messages.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/messages.py#L81"
module: "miniproto.messages"
---

## `miniproto.messages.message_from_send_result`

```python
message_from_send_result(result: object, *, peer: Peer, text: str, entities: Iterable[object] = (), random_id: int | None = None) -> Message
```

Normalize a send response, retaining supplied values when Telegram omits a message.

**Parameters:**

- **result** (<code>object</code>) – Raw send result or update container.
- **peer** (<code>[Peer](/reference/python/miniproto/types/peer/)</code>) – Destination peer used as the fallback message peer.
- **text** (<code>str</code>) – Submitted text used if no raw message is present.
- **entities** (<code>Iterable[object]</code>) – Submitted entities used if Telegram did not return entities.
- **random_id** (<code>int | None</code>) – Request identifier used to correlate the server-assigned message ID.

**Returns:**

- <code>[Message](/reference/python/miniproto/types/message/)</code> – The matching concrete message or the submitted text with the ID assigned by Telegram. If the response omits both message and ID, the fallback uses ID `0` and the current UTC time.
