---
title: "aiComposeTone"
description: "Telegram type aiComposeTone returning AiComposeTone."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "aiComposeTone"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xcff63ea9"
---

## Signature

```tl
aiComposeTone#cff63ea9 flags:# creator:flags.0?true id:long access_hash:long slug:string title:string emoji_id:flags.1?long prompt:flags.4?string installs_count:flags.2?int author_id:flags.3?long example_english:flags.5?AiComposeToneExample = AiComposeTone;
```

## Result type

`AiComposeTone`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| creator | flags.0?true | flags.0 | — |  |
| id | long | — | — |  |
| access_hash | long | — | — |  |
| slug | string | — | — |  |
| title | string | — | — |  |
| emoji_id | flags.1?long | flags.1 | — |  |
| prompt | flags.4?string | flags.4 | — |  |
| installs_count | flags.2?int | flags.2 | — |  |
| author_id | flags.3?long | flags.3 | — |  |
| example_english | flags.5?AiComposeToneExample | flags.5 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| creator | 0 | Controlled by `flags`; present when this bit is set. |
| emoji_id | 1 | Controlled by `flags`; present when this bit is set. |
| prompt | 4 | Controlled by `flags`; present when this bit is set. |
| installs_count | 2 | Controlled by `flags`; present when this bit is set. |
| author_id | 3 | Controlled by `flags`; present when this bit is set. |
| example_english | 5 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AiComposeTone
```

Public access: `miniproto.raw.types.AiComposeTone`.

## Result family

[`AiComposeTone`](/reference/telegram/types/results/ai-compose-tone/)

## Relationships

- Result family: [`AiComposeTone`](/reference/telegram/types/results/ai-compose-tone/)
- Related constructors: [`aiComposeToneDefault`](/reference/telegram/types/base/ai-compose-tone-default/)
- Accepted by: [`aicompose.tones`](/reference/telegram/types/aicompose/tones/)
- Returned by: [`aicompose.createTone()`](/reference/telegram/functions/aicompose/create-tone/), [`aicompose.updateTone()`](/reference/telegram/functions/aicompose/update-tone/)

[Schema sources](/reference/telegram/#provenance)
