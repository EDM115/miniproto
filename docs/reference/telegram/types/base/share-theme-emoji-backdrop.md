---
title: "shareThemeEmojiBackdrop"
description: "Telegram type shareThemeEmojiBackdrop returning ShareTheme."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "shareThemeEmojiBackdrop"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x64b334e1"
---

## Signature

```tl
shareThemeEmojiBackdrop#64b334e1 flags:# backdrop_id:flags.0?int emojis:flags.1?Vector<Reaction> = ShareTheme;
```

## Result type

`ShareTheme`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| backdrop_id | flags.0?int | flags.0 | — |  |
| emojis | flags.1?Vector<Reaction> | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| backdrop_id | 0 | Controlled by `flags`; present when this bit is set. |
| emojis | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ShareThemeEmojiBackdrop
```

Public access: `miniproto.raw.types.ShareThemeEmojiBackdrop`.

## Result family

[`ShareTheme`](/reference/telegram/types/results/share-theme/)

## Relationships

- Result family: [`ShareTheme`](/reference/telegram/types/results/share-theme/)
- Related constructors: [`inputShareThemeGift`](/reference/telegram/types/base/input-share-theme-gift/), [`shareThemeDefault`](/reference/telegram/types/base/share-theme-default/), [`shareThemeGift`](/reference/telegram/types/base/share-theme-gift/)
- Accepted by: [`messages.setShareTheme()`](/reference/telegram/functions/messages/set-share-theme/), [`channelFull`](/reference/telegram/types/base/channel-full/), [`userFull`](/reference/telegram/types/base/user-full/)

[Schema sources](/reference/telegram/#provenance)
