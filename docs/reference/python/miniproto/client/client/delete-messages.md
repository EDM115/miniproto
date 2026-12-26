---
title: "miniproto.client.Client.delete_messages"
description: "Delete one or more messages and return Telegram's raw affected-history result."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.client.Client.delete_messages"
source_path: "src/miniproto/client.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/client.py#L1350"
aliases: ["miniproto.Client.delete_messages"]
module: "miniproto.client"
---

## `miniproto.client.Client.delete_messages()`

```python
delete_messages(peer: Peer | str | int, message_ids: int | Iterable[int], *, revoke: bool = True, request_timeout: float | None = None, flood_sleep_threshold: int | None = None, retry: bool | None = None) -> object
```

Delete one or more messages and return Telegram's raw affected-history result.

Channel deletions are scoped to the supplied channel. Private chats and basic groups share an ID sequence. Telegram's regular deletion method receives only the IDs, so the supplied peer cannot protect a message from another chat if the IDs are wrong. Use the separate raw scheduled or quick-reply deletion methods for those message boxes.

**Parameters:**

- **peer** (<code>[Peer](/reference/python/miniproto/types/peer/) | str | int</code>) – Conversation containing the messages.
- **message_ids** (<code>int | Iterable[int]</code>) – One message ID or an iterable of message IDs to delete.
- **revoke** (<code>bool</code>) – Whether non-channel deletions should be revoked for other participants, defaulting to `True`.
- **request_timeout** (<code>float | None</code>) – Optional per-request timeout overriding client configuration.
- **flood_sleep_threshold** (<code>int | None</code>) – Optional maximum flood-wait seconds to sleep automatically.
- **retry** (<code>bool | None</code>) – Whether to force or suppress retry eligibility.

**Raises:**

- <code>ValueError</code> – If `message_ids` is empty.
