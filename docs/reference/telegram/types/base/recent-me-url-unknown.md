---
title: "recentMeUrlUnknown"
description: "Telegram type recentMeUrlUnknown returning RecentMeUrl."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "recentMeUrlUnknown"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x46e1d13d"
---

## Signature

```tl
recentMeUrlUnknown#46e1d13d url:string = RecentMeUrl;
```

## Result type

`RecentMeUrl`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| url | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import RecentMeUrlUnknown
```

Public access: `miniproto.raw.types.RecentMeUrlUnknown`.

## Result family

[`RecentMeUrl`](/reference/telegram/types/results/recent-me-url/)

## Relationships

- Result family: [`RecentMeUrl`](/reference/telegram/types/results/recent-me-url/)
- Related constructors: [`recentMeUrlChat`](/reference/telegram/types/base/recent-me-url-chat/), [`recentMeUrlChatInvite`](/reference/telegram/types/base/recent-me-url-chat-invite/), [`recentMeUrlStickerSet`](/reference/telegram/types/base/recent-me-url-sticker-set/), [`recentMeUrlUser`](/reference/telegram/types/base/recent-me-url-user/)
- Accepted by: [`help.recentMeUrls`](/reference/telegram/types/help/recent-me-urls/)

[Schema sources](/reference/telegram/#provenance)
