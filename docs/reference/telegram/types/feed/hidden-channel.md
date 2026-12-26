---
title: "feed.hiddenChannel"
description: "Telegram type feed.hiddenChannel returning feed.HiddenChannel."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "feed.hiddenChannel"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "feed"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb1e5b0c4"
---

## Signature

```tl
feed.hiddenChannel#b1e5b0c4 peer:Peer hidden_at:int = feed.HiddenChannel;
```

## Result type

`feed.HiddenChannel`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | Peer | — | — |  |
| hidden_at | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import FeedHiddenChannel
```

Public access: `miniproto.raw.types.FeedHiddenChannel`.

## Result family

[`feed.HiddenChannel`](/reference/telegram/types/results/feed-hidden-channel/)

## Relationships

- Result family: [`feed.HiddenChannel`](/reference/telegram/types/results/feed-hidden-channel/)
- Accepted by: [`feed.hiddenChannels`](/reference/telegram/types/feed/hidden-channels/)

[Schema sources](/reference/telegram/#provenance)
