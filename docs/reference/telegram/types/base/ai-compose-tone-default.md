---
title: "aiComposeToneDefault"
description: "Telegram type aiComposeToneDefault returning AiComposeTone."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "aiComposeToneDefault"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x9bad6414"
---

## Signature

```tl
aiComposeToneDefault#9bad6414 tone:string emoji_id:long title:string = AiComposeTone;
```

## Result type

`AiComposeTone`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| tone | string | — | — |  |
| emoji_id | long | — | — |  |
| title | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import AiComposeToneDefault
```

Public access: `miniproto.raw.types.AiComposeToneDefault`.

## Result family

[`AiComposeTone`](/reference/telegram/types/results/ai-compose-tone/)

## Relationships

- Result family: [`AiComposeTone`](/reference/telegram/types/results/ai-compose-tone/)
- Related constructors: [`aiComposeTone`](/reference/telegram/types/base/ai-compose-tone/)
- Accepted by: [`aicompose.tones`](/reference/telegram/types/aicompose/tones/)
- Returned by: [`aicompose.createTone()`](/reference/telegram/functions/aicompose/create-tone/), [`aicompose.updateTone()`](/reference/telegram/functions/aicompose/update-tone/)

[Schema sources](/reference/telegram/#provenance)
