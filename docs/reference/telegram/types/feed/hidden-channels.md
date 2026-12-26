---
title: "feed.hiddenChannels"
description: "Telegram type feed.hiddenChannels returning feed.HiddenChannels."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "feed.hiddenChannels"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "feed"
layer: 238
schema_source: "tdlib"
constructor_id: "0x0a5c48fa"
---

## Signature

```tl
feed.hiddenChannels#0a5c48fa count:int items:Vector<feed.HiddenChannel> chats:Vector<Chat> users:Vector<User> next_offset:string = feed.HiddenChannels;
```

## Result type

`feed.HiddenChannels`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |
| items | Vector<feed.HiddenChannel> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |
| next_offset | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import FeedHiddenChannels
```

Public access: `miniproto.raw.types.FeedHiddenChannels`.

## Result family

[`feed.HiddenChannels`](/reference/telegram/types/results/feed-hidden-channels/)

## Relationships

- Result family: [`feed.HiddenChannels`](/reference/telegram/types/results/feed-hidden-channels/)
- Returned by: [`feed.getHiddenChannels()`](/reference/telegram/functions/feed/get-hidden-channels/)

[Schema sources](/reference/telegram/#provenance)
