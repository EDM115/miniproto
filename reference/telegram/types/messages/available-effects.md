# messages.availableEffects

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/available-effects/

## Signature

```tl
messages.availableEffects#bddb616e hash:int effects:Vector<AvailableEffect> documents:Vector<Document> = messages.AvailableEffects;
```

## Result type

`messages.AvailableEffects`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — |  |
| effects | Vector<AvailableEffect> | — | — |  |
| documents | Vector<Document> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesAvailableEffects
```

Public access: `miniproto.raw.types.MessagesAvailableEffects`.

## Result family

[`messages.AvailableEffects`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-available-effects.md)

## Relationships

- Result family: [`messages.AvailableEffects`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-available-effects.md)
- Related constructors: [`messages.availableEffectsNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/available-effects-not-modified.md)
- Returned by: [`messages.getAvailableEffects()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-available-effects.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
