---
title: "emojiList"
description: "Telegram type emojiList returning EmojiList."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "emojiList"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x7a1e11d1"
---

## Signature

```tl
emojiList#7a1e11d1 hash:long document_id:Vector<long> = EmojiList;
```

## Result type

`EmojiList`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| document_id | Vector<long> | — | — |  |

## Python binding

```python
from miniproto.raw.types import EmojiList
```

Public access: `miniproto.raw.types.EmojiList`.

## Result family

[`EmojiList`](/reference/telegram/types/results/emoji-list/)

## Relationships

- Result family: [`EmojiList`](/reference/telegram/types/results/emoji-list/)
- Related constructors: [`emojiListNotModified`](/reference/telegram/types/base/emoji-list-not-modified/)
- Returned by: [`account.getChannelRestrictedStatusEmojis()`](/reference/telegram/functions/account/get-channel-restricted-status-emojis/), [`account.getDefaultBackgroundEmojis()`](/reference/telegram/functions/account/get-default-background-emojis/), [`account.getDefaultGroupPhotoEmojis()`](/reference/telegram/functions/account/get-default-group-photo-emojis/), [`account.getDefaultProfilePhotoEmojis()`](/reference/telegram/functions/account/get-default-profile-photo-emojis/), [`messages.searchCustomEmoji()`](/reference/telegram/functions/messages/search-custom-emoji/)

[Schema sources](/reference/telegram/#provenance)
