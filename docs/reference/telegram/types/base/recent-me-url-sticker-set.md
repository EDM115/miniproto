---
title: "recentMeUrlStickerSet"
description: "Telegram type recentMeUrlStickerSet returning RecentMeUrl."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "recentMeUrlStickerSet"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xbc0a57dc"
---

## Signature

```tl
recentMeUrlStickerSet#bc0a57dc url:string set:StickerSetCovered = RecentMeUrl;
```

## Result type

`RecentMeUrl`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| url | string | — | — |  |
| set | StickerSetCovered | — | — |  |

## Python binding

```python
from miniproto.raw.types import RecentMeUrlStickerSet
```

Public access: `miniproto.raw.types.RecentMeUrlStickerSet`.

## Result family

[`RecentMeUrl`](/reference/telegram/types/results/recent-me-url/)

## Relationships

- Result family: [`RecentMeUrl`](/reference/telegram/types/results/recent-me-url/)
- Related constructors: [`recentMeUrlChat`](/reference/telegram/types/base/recent-me-url-chat/), [`recentMeUrlChatInvite`](/reference/telegram/types/base/recent-me-url-chat-invite/), [`recentMeUrlUnknown`](/reference/telegram/types/base/recent-me-url-unknown/), [`recentMeUrlUser`](/reference/telegram/types/base/recent-me-url-user/)
- Accepted by: [`help.recentMeUrls`](/reference/telegram/types/help/recent-me-urls/)

[Schema sources](/reference/telegram/#provenance)
