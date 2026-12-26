# aiComposeTone

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/ai-compose-tone/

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

[`AiComposeTone`](https://edm115.github.io/miniproto/reference/telegram/types/results/ai-compose-tone.md)

## Relationships

- Result family: [`AiComposeTone`](https://edm115.github.io/miniproto/reference/telegram/types/results/ai-compose-tone.md)
- Related constructors: [`aiComposeToneDefault`](https://edm115.github.io/miniproto/reference/telegram/types/base/ai-compose-tone-default.md)
- Accepted by: [`aicompose.tones`](https://edm115.github.io/miniproto/reference/telegram/types/aicompose/tones.md)
- Returned by: [`aicompose.createTone()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/create-tone.md), [`aicompose.updateTone()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/update-tone.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
