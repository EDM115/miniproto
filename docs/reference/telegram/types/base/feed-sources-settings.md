---
title: "feedSourcesSettings"
description: "Telegram type feedSourcesSettings returning FeedSourcesSettings."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "feedSourcesSettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x13e71cbc"
---

## Signature

```tl
feedSourcesSettings#13e71cbc flags:# exclude_archive:flags.0?true filter_ids:flags.1?Vector<int> = FeedSourcesSettings;
```

## Result type

`FeedSourcesSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| exclude_archive | flags.0?true | flags.0 | — |  |
| filter_ids | flags.1?Vector<int> | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| exclude_archive | 0 | Controlled by `flags`; present when this bit is set. |
| filter_ids | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import FeedSourcesSettings
```

Public access: `miniproto.raw.types.FeedSourcesSettings`.

## Result family

[`FeedSourcesSettings`](/reference/telegram/types/results/feed-sources-settings/)

## Relationships

- Result family: [`FeedSourcesSettings`](/reference/telegram/types/results/feed-sources-settings/)
- Accepted by: [`feed.getFeed()`](/reference/telegram/functions/feed/get-feed/)

[Schema sources](/reference/telegram/#provenance)
