---
title: "shareThemeGift"
description: "Telegram type shareThemeGift returning ShareTheme."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "shareThemeGift"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xebece66d"
---

## Signature

```tl
shareThemeGift#ebece66d stargift:StarGift = ShareTheme;
```

## Result type

`ShareTheme`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| stargift | StarGift | — | — |  |

## Python binding

```python
from miniproto.raw.types import ShareThemeGift
```

Public access: `miniproto.raw.types.ShareThemeGift`.

## Result family

[`ShareTheme`](/reference/telegram/types/results/share-theme/)

## Relationships

- Result family: [`ShareTheme`](/reference/telegram/types/results/share-theme/)
- Related constructors: [`inputShareThemeGift`](/reference/telegram/types/base/input-share-theme-gift/), [`shareThemeDefault`](/reference/telegram/types/base/share-theme-default/), [`shareThemeEmojiBackdrop`](/reference/telegram/types/base/share-theme-emoji-backdrop/)
- Accepted by: [`messages.setShareTheme()`](/reference/telegram/functions/messages/set-share-theme/), [`channelFull`](/reference/telegram/types/base/channel-full/), [`userFull`](/reference/telegram/types/base/user-full/)

[Schema sources](/reference/telegram/#provenance)
