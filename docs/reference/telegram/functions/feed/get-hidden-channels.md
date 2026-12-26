---
title: "feed.getHiddenChannels"
description: "Telegram function feed.getHiddenChannels() returning feed.HiddenChannels."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "feed.getHiddenChannels"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "feed"
layer: 238
schema_source: "tdlib"
constructor_id: "0xed7bf82b"
---

## Signature

```tl
feed.getHiddenChannels#ed7bf82b flags:# query:flags.0?string offset:string limit:int = feed.HiddenChannels;
```

## Result type

`feed.HiddenChannels`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| query | flags.0?string | flags.0 | — |  |
| offset | string | — | — |  |
| limit | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| query | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import FeedGetHiddenChannels
```

Public access: `miniproto.raw.functions.FeedGetHiddenChannels`.

## Result family

[`feed.HiddenChannels`](/reference/telegram/types/results/feed-hidden-channels/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`feed.HiddenChannels`](/reference/telegram/types/results/feed-hidden-channels/)
Known selected constructors: [`feed.hiddenChannels`](/reference/telegram/types/feed/hidden-channels/)

[Schema sources](/reference/telegram/#provenance)
