---
title: "emojiStatusCollectible"
description: "Telegram type emojiStatusCollectible returning EmojiStatus."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "emojiStatusCollectible"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x7184603b"
---

## Signature

```tl
emojiStatusCollectible#7184603b flags:# collectible_id:long document_id:long title:string slug:string pattern_document_id:long center_color:int edge_color:int pattern_color:int text_color:int until:flags.0?int = EmojiStatus;
```

## Result type

`EmojiStatus`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| collectible_id | long | — | — |  |
| document_id | long | — | — |  |
| title | string | — | — |  |
| slug | string | — | — |  |
| pattern_document_id | long | — | — |  |
| center_color | int | — | — |  |
| edge_color | int | — | — |  |
| pattern_color | int | — | — |  |
| text_color | int | — | — |  |
| until | flags.0?int | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| until | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import EmojiStatusCollectible
```

Public access: `miniproto.raw.types.EmojiStatusCollectible`.

## Result family

[`EmojiStatus`](/reference/telegram/types/results/emoji-status/)

## Relationships

- Result family: [`EmojiStatus`](/reference/telegram/types/results/emoji-status/)
- Related constructors: [`emojiStatus`](/reference/telegram/types/base/emoji-status/), [`emojiStatusEmpty`](/reference/telegram/types/base/emoji-status-empty/), [`inputEmojiStatusCollectible`](/reference/telegram/types/base/input-emoji-status-collectible/)
- Accepted by: [`account.updateEmojiStatus()`](/reference/telegram/functions/account/update-emoji-status/), [`bots.updateUserEmojiStatus()`](/reference/telegram/functions/bots/update-user-emoji-status/), [`channels.updateEmojiStatus()`](/reference/telegram/functions/channels/update-emoji-status/), [`account.emojiStatuses`](/reference/telegram/types/account/emoji-statuses/), [`channel`](/reference/telegram/types/base/channel/), [`channelAdminLogEventActionChangeEmojiStatus`](/reference/telegram/types/base/channel-admin-log-event-action-change-emoji-status/), [`updateUserEmojiStatus`](/reference/telegram/types/base/update-user-emoji-status/), [`user`](/reference/telegram/types/base/user/)

[Schema sources](/reference/telegram/#provenance)
