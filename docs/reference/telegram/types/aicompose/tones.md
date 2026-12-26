---
title: "aicompose.tones"
description: "Telegram type aicompose.tones returning aicompose.Tones."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "aicompose.tones"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "aicompose"
layer: 238
schema_source: "tdlib"
constructor_id: "0x6c9d0efe"
---

## Signature

```tl
aicompose.tones#6c9d0efe hash:long tones:Vector<AiComposeTone> users:Vector<User> = aicompose.Tones;
```

## Result type

`aicompose.Tones`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| tones | Vector<AiComposeTone> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AicomposeTones
```

Public access: `miniproto.raw.types.AicomposeTones`.

## Result family

[`aicompose.Tones`](/reference/telegram/types/results/aicompose-tones/)

## Relationships

- Result family: [`aicompose.Tones`](/reference/telegram/types/results/aicompose-tones/)
- Related constructors: [`aicompose.tonesNotModified`](/reference/telegram/types/aicompose/tones-not-modified/)
- Returned by: [`aicompose.getTone()`](/reference/telegram/functions/aicompose/get-tone/), [`aicompose.getTones()`](/reference/telegram/functions/aicompose/get-tones/)

[Schema sources](/reference/telegram/#provenance)
