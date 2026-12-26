---
title: "messages.searchCounter"
description: "Telegram type messages.searchCounter returning messages.SearchCounter."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.searchCounter"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe844ebff"
---

## Signature

```tl
messages.searchCounter#e844ebff flags:# inexact:flags.1?true filter:MessagesFilter count:int = messages.SearchCounter;
```

## Result type

`messages.SearchCounter`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| inexact | flags.1?true | flags.1 | — |  |
| filter | MessagesFilter | — | — |  |
| count | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| inexact | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesSearchCounter
```

Public access: `miniproto.raw.types.MessagesSearchCounter`.

## Result family

[`messages.SearchCounter`](/reference/telegram/types/results/messages-search-counter/)

## Relationships

- Result family: [`messages.SearchCounter`](/reference/telegram/types/results/messages-search-counter/)
- Returned by: [`messages.getSearchCounters()`](/reference/telegram/functions/messages/get-search-counters/)

[Schema sources](/reference/telegram/#provenance)
