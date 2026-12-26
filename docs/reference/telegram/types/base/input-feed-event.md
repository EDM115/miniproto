---
title: "inputFeedEvent"
description: "Telegram type inputFeedEvent returning InputFeedEvent."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputFeedEvent"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x6f89170e"
---

## Signature

```tl
inputFeedEvent#6f89170e peer:InputPeer msg_id:int action:string surface:string flags:# recommendation_id:flags.0?long recommendation_rank:flags.1?int recommendation_role:flags.2?string kind:flags.3?string duration_ms:flags.4?int event_time:flags.5?int random_id:flags.6?long = InputFeedEvent;
```

## Result type

`InputFeedEvent`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | InputPeer | — | — |  |
| msg_id | int | — | — |  |
| action | string | — | — |  |
| surface | string | — | — |  |
| flags | # | flag word | — |  |
| recommendation_id | flags.0?long | flags.0 | — |  |
| recommendation_rank | flags.1?int | flags.1 | — |  |
| recommendation_role | flags.2?string | flags.2 | — |  |
| kind | flags.3?string | flags.3 | — |  |
| duration_ms | flags.4?int | flags.4 | — |  |
| event_time | flags.5?int | flags.5 | — |  |
| random_id | flags.6?long | flags.6 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| recommendation_id | 0 | Controlled by `flags`; present when this bit is set. |
| recommendation_rank | 1 | Controlled by `flags`; present when this bit is set. |
| recommendation_role | 2 | Controlled by `flags`; present when this bit is set. |
| kind | 3 | Controlled by `flags`; present when this bit is set. |
| duration_ms | 4 | Controlled by `flags`; present when this bit is set. |
| event_time | 5 | Controlled by `flags`; present when this bit is set. |
| random_id | 6 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputFeedEvent
```

Public access: `miniproto.raw.types.InputFeedEvent`.

## Result family

[`InputFeedEvent`](/reference/telegram/types/results/input-feed-event/)

## Relationships

- Result family: [`InputFeedEvent`](/reference/telegram/types/results/input-feed-event/)
- Accepted by: [`messages.reportFeedEvents()`](/reference/telegram/functions/messages/report-feed-events/)

[Schema sources](/reference/telegram/#provenance)
