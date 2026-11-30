---
title: "recentMeUrlChatInvite"
description: "Telegram type recentMeUrlChatInvite returning RecentMeUrl."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "recentMeUrlChatInvite"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xeb49081d"
---

## Signature

```tl
recentMeUrlChatInvite#eb49081d url:string chat_invite:ChatInvite = RecentMeUrl;
```

## Result type

`RecentMeUrl`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| url | string | — | — |  |
| chat_invite | ChatInvite | — | — |  |

## Python binding

```python
from miniproto.raw.types import RecentMeUrlChatInvite
```

Public access: `miniproto.raw.types.RecentMeUrlChatInvite`.

## Result family

[`RecentMeUrl`](/reference/telegram/types/results/recent-me-url/)

## Relationships

- Result family: [`RecentMeUrl`](/reference/telegram/types/results/recent-me-url/)
- Related constructors: [`recentMeUrlChat`](/reference/telegram/types/base/recent-me-url-chat/), [`recentMeUrlStickerSet`](/reference/telegram/types/base/recent-me-url-sticker-set/), [`recentMeUrlUnknown`](/reference/telegram/types/base/recent-me-url-unknown/), [`recentMeUrlUser`](/reference/telegram/types/base/recent-me-url-user/)
- Accepted by: [`help.recentMeUrls`](/reference/telegram/types/help/recent-me-urls/)

[Schema sources](/reference/telegram/#provenance)
