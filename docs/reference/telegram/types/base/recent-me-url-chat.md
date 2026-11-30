---
title: "recentMeUrlChat"
description: "Telegram type recentMeUrlChat returning RecentMeUrl."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "recentMeUrlChat"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xb2da71d2"
---

## Signature

```tl
recentMeUrlChat#b2da71d2 url:string chat_id:long = RecentMeUrl;
```

## Result type

`RecentMeUrl`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| url | string | — | — |  |
| chat_id | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import RecentMeUrlChat
```

Public access: `miniproto.raw.types.RecentMeUrlChat`.

## Result family

[`RecentMeUrl`](/reference/telegram/types/results/recent-me-url/)

## Relationships

- Result family: [`RecentMeUrl`](/reference/telegram/types/results/recent-me-url/)
- Related constructors: [`recentMeUrlChatInvite`](/reference/telegram/types/base/recent-me-url-chat-invite/), [`recentMeUrlStickerSet`](/reference/telegram/types/base/recent-me-url-sticker-set/), [`recentMeUrlUnknown`](/reference/telegram/types/base/recent-me-url-unknown/), [`recentMeUrlUser`](/reference/telegram/types/base/recent-me-url-user/)
- Accepted by: [`help.recentMeUrls`](/reference/telegram/types/help/recent-me-urls/)

[Schema sources](/reference/telegram/#provenance)
