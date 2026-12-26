---
title: "messages.emojiGroups"
description: "Telegram type messages.emojiGroups returning messages.EmojiGroups."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.emojiGroups"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x881fb94b"
---

## Signature

```tl
messages.emojiGroups#881fb94b hash:int groups:Vector<EmojiGroup> = messages.EmojiGroups;
```

## Result type

`messages.EmojiGroups`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — |  |
| groups | Vector<EmojiGroup> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesEmojiGroups
```

Public access: `miniproto.raw.types.MessagesEmojiGroups`.

## Result family

[`messages.EmojiGroups`](/reference/telegram/types/results/messages-emoji-groups/)

## Relationships

- Result family: [`messages.EmojiGroups`](/reference/telegram/types/results/messages-emoji-groups/)
- Related constructors: [`messages.emojiGroupsNotModified`](/reference/telegram/types/messages/emoji-groups-not-modified/)
- Returned by: [`messages.getEmojiGroups()`](/reference/telegram/functions/messages/get-emoji-groups/), [`messages.getEmojiProfilePhotoGroups()`](/reference/telegram/functions/messages/get-emoji-profile-photo-groups/), [`messages.getEmojiStatusGroups()`](/reference/telegram/functions/messages/get-emoji-status-groups/), [`messages.getEmojiStickerGroups()`](/reference/telegram/functions/messages/get-emoji-sticker-groups/)

[Schema sources](/reference/telegram/#provenance)
