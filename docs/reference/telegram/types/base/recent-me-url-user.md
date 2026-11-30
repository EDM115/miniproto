---
title: "recentMeUrlUser"
description: "Telegram type recentMeUrlUser returning RecentMeUrl."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "recentMeUrlUser"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xb92c09e2"
---

## Signature

```tl
recentMeUrlUser#b92c09e2 url:string user_id:long = RecentMeUrl;
```

## Result type

`RecentMeUrl`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| url | string | — | — |  |
| user_id | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import RecentMeUrlUser
```

Public access: `miniproto.raw.types.RecentMeUrlUser`.

## Result family

[`RecentMeUrl`](/reference/telegram/types/results/recent-me-url/)

## Relationships

- Result family: [`RecentMeUrl`](/reference/telegram/types/results/recent-me-url/)
- Related constructors: [`recentMeUrlChat`](/reference/telegram/types/base/recent-me-url-chat/), [`recentMeUrlChatInvite`](/reference/telegram/types/base/recent-me-url-chat-invite/), [`recentMeUrlStickerSet`](/reference/telegram/types/base/recent-me-url-sticker-set/), [`recentMeUrlUnknown`](/reference/telegram/types/base/recent-me-url-unknown/)
- Accepted by: [`help.recentMeUrls`](/reference/telegram/types/help/recent-me-urls/)

[Schema sources](/reference/telegram/#provenance)
