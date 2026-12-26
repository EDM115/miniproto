---
title: "inputShareThemeGift"
description: "Telegram type inputShareThemeGift returning ShareTheme."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputShareThemeGift"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3fb92b5b"
---

## Signature

```tl
inputShareThemeGift#3fb92b5b stargift:InputSavedStarGift = ShareTheme;
```

## Result type

`ShareTheme`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| stargift | InputSavedStarGift | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputShareThemeGift
```

Public access: `miniproto.raw.types.InputShareThemeGift`.

## Result family

[`ShareTheme`](/reference/telegram/types/results/share-theme/)

## Relationships

- Result family: [`ShareTheme`](/reference/telegram/types/results/share-theme/)
- Related constructors: [`shareThemeDefault`](/reference/telegram/types/base/share-theme-default/), [`shareThemeEmojiBackdrop`](/reference/telegram/types/base/share-theme-emoji-backdrop/), [`shareThemeGift`](/reference/telegram/types/base/share-theme-gift/)
- Accepted by: [`messages.setShareTheme()`](/reference/telegram/functions/messages/set-share-theme/), [`channelFull`](/reference/telegram/types/base/channel-full/), [`userFull`](/reference/telegram/types/base/user-full/)

[Schema sources](/reference/telegram/#provenance)
