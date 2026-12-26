---
title: "inputEmojiStatusCollectible"
description: "Telegram type inputEmojiStatusCollectible returning EmojiStatus."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputEmojiStatusCollectible"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x07141dbf"
---

## Signature

```tl
inputEmojiStatusCollectible#07141dbf flags:# collectible_id:long until:flags.0?int = EmojiStatus;
```

## Result type

`EmojiStatus`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| collectible_id | long | — | — |  |
| until | flags.0?int | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| until | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputEmojiStatusCollectible
```

Public access: `miniproto.raw.types.InputEmojiStatusCollectible`.

## Result family

[`EmojiStatus`](/reference/telegram/types/results/emoji-status/)

## Relationships

- Result family: [`EmojiStatus`](/reference/telegram/types/results/emoji-status/)
- Related constructors: [`emojiStatus`](/reference/telegram/types/base/emoji-status/), [`emojiStatusCollectible`](/reference/telegram/types/base/emoji-status-collectible/), [`emojiStatusEmpty`](/reference/telegram/types/base/emoji-status-empty/)
- Accepted by: [`account.updateEmojiStatus()`](/reference/telegram/functions/account/update-emoji-status/), [`bots.updateUserEmojiStatus()`](/reference/telegram/functions/bots/update-user-emoji-status/), [`channels.updateEmojiStatus()`](/reference/telegram/functions/channels/update-emoji-status/), [`account.emojiStatuses`](/reference/telegram/types/account/emoji-statuses/), [`channel`](/reference/telegram/types/base/channel/), [`channelAdminLogEventActionChangeEmojiStatus`](/reference/telegram/types/base/channel-admin-log-event-action-change-emoji-status/), [`updateUserEmojiStatus`](/reference/telegram/types/base/update-user-emoji-status/), [`user`](/reference/telegram/types/base/user/)

[Schema sources](/reference/telegram/#provenance)
