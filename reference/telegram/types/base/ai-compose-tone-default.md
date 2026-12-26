# aiComposeToneDefault

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/ai-compose-tone-default/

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

[`AiComposeTone`](https://edm115.github.io/miniproto/reference/telegram/types/results/ai-compose-tone.md)

## Relationships

- Result family: [`AiComposeTone`](https://edm115.github.io/miniproto/reference/telegram/types/results/ai-compose-tone.md)
- Related constructors: [`aiComposeTone`](https://edm115.github.io/miniproto/reference/telegram/types/base/ai-compose-tone.md)
- Accepted by: [`aicompose.tones`](https://edm115.github.io/miniproto/reference/telegram/types/aicompose/tones.md)
- Returned by: [`aicompose.createTone()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/create-tone.md), [`aicompose.updateTone()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/update-tone.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
