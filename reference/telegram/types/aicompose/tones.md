# aicompose.tones

Source: https://edm115.github.io/miniproto/reference/telegram/types/aicompose/tones/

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

[`aicompose.Tones`](https://edm115.github.io/miniproto/reference/telegram/types/results/aicompose-tones.md)

## Relationships

- Result family: [`aicompose.Tones`](https://edm115.github.io/miniproto/reference/telegram/types/results/aicompose-tones.md)
- Related constructors: [`aicompose.tonesNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/aicompose/tones-not-modified.md)
- Returned by: [`aicompose.getTone()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/get-tone.md), [`aicompose.getTones()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/get-tones.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
