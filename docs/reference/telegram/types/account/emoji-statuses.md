---
title: "account.emojiStatuses"
description: "Telegram type account.emojiStatuses returning account.EmojiStatuses."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.emojiStatuses"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x90c467d1"
---

## Signature

```tl
account.emojiStatuses#90c467d1 hash:long statuses:Vector<EmojiStatus> = account.EmojiStatuses;
```

## Result type

`account.EmojiStatuses`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| statuses | Vector<EmojiStatus> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountEmojiStatuses
```

Public access: `miniproto.raw.types.AccountEmojiStatuses`.

## Result family

[`account.EmojiStatuses`](/reference/telegram/types/results/account-emoji-statuses/)

## Relationships

- Result family: [`account.EmojiStatuses`](/reference/telegram/types/results/account-emoji-statuses/)
- Related constructors: [`account.emojiStatusesNotModified`](/reference/telegram/types/account/emoji-statuses-not-modified/)
- Returned by: [`account.getChannelDefaultEmojiStatuses()`](/reference/telegram/functions/account/get-channel-default-emoji-statuses/), [`account.getCollectibleEmojiStatuses()`](/reference/telegram/functions/account/get-collectible-emoji-statuses/), [`account.getDefaultEmojiStatuses()`](/reference/telegram/functions/account/get-default-emoji-statuses/), [`account.getRecentEmojiStatuses()`](/reference/telegram/functions/account/get-recent-emoji-statuses/)

[Schema sources](/reference/telegram/#provenance)
