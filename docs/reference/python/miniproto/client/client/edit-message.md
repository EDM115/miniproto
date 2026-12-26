---
title: "miniproto.client.Client.edit_message"
description: "Edit a message's text and optional media settings, returning the updated message."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.client.Client.edit_message"
source_path: "src/miniproto/client.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/client.py#L1257"
aliases: ["miniproto.Client.edit_message"]
module: "miniproto.client"
---

## `miniproto.client.Client.edit_message()`

```python
edit_message(peer: Peer | str | int, message_id: int, text: str | None = None, *, parse_mode: str | None = None, entities: Iterable[object] | None = None, no_webpage: bool = False, invert_media: bool = False, media: object | None = None, reply_markup: object | None = None, schedule_date: int | None = None, schedule_repeat_period: int | None = None, quick_reply_shortcut_id: int | None = None, rich_message: object | None = None, request_timeout: float | None = None, flood_sleep_threshold: int | None = None, retry: bool | None = None) -> Message
```

Edit a message's text and optional media settings, returning the updated message.

Explicit `entities` take precedence over `parse_mode`. Request timeout, flood-wait and retry arguments follow `invoke` semantics.

**Parameters:**

- **peer** (<code>[Peer](/reference/python/miniproto/types/peer/) | str | int</code>) – Conversation containing the target message.
- **message_id** (<code>int</code>) – Telegram message ID to edit within `peer`.
- **text** (<code>str | None</code>) – Replacement text. Omit it for a media, markup or schedule-only edit.
- **parse_mode** (<code>str | None</code>) – Optional parser for `text` when explicit entities are absent.
- **entities** (<code>Iterable[object] | None</code>) – Optional low-level formatting entities that bypass `parse_mode`.
- **no_webpage** (<code>bool</code>) – Whether Telegram should suppress an automatic webpage preview.
- **invert_media** (<code>bool</code>) – Whether Telegram should place existing media after the text when supported.
- **media** (<code>object | None</code>) – Optional replacement raw input-media object.
- **reply_markup** (<code>object | None</code>) – Optional replacement raw reply-markup object.
- **schedule_date** (<code>int | None</code>) – Optional Unix timestamp for scheduled editing where Telegram permits it.
- **schedule_repeat_period** (<code>int | None</code>) – Optional interval in seconds for a recurring scheduled message.
- **quick_reply_shortcut_id** (<code>int | None</code>) – Optional quick-reply shortcut context identifier.
- **rich_message** (<code>object | None</code>) – Optional raw Telegram rich message document.
- **request_timeout** (<code>float | None</code>) – Optional per-request timeout overriding client configuration.
- **flood_sleep_threshold** (<code>int | None</code>) – Optional maximum flood-wait seconds to sleep automatically.
- **retry** (<code>bool | None</code>) – Whether to force or suppress retry eligibility.

**Returns:**

- <code>[Message](/reference/python/miniproto/types/message/)</code> – The matching edited message. When Telegram omits it, the fallback keeps the requested message ID, submitted text and current UTC time.
