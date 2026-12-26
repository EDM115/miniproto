---
title: "help.recentMeUrls"
description: "Telegram type help.recentMeUrls returning help.RecentMeUrls."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "help.recentMeUrls"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 238
schema_source: "tdlib"
constructor_id: "0x0e0310d7"
---

## Signature

```tl
help.recentMeUrls#0e0310d7 urls:Vector<RecentMeUrl> chats:Vector<Chat> users:Vector<User> = help.RecentMeUrls;
```

## Result type

`help.RecentMeUrls`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| urls | Vector<RecentMeUrl> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import HelpRecentMeUrls
```

Public access: `miniproto.raw.types.HelpRecentMeUrls`.

## Result family

[`help.RecentMeUrls`](/reference/telegram/types/results/help-recent-me-urls/)

## Relationships

- Result family: [`help.RecentMeUrls`](/reference/telegram/types/results/help-recent-me-urls/)
- Returned by: [`help.getRecentMeUrls()`](/reference/telegram/functions/help/get-recent-me-urls/)

[Schema sources](/reference/telegram/#provenance)
