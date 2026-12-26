# messages.availableReactions

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/available-reactions/

## Signature

```tl
messages.availableReactions#768e3aad hash:int reactions:Vector<AvailableReaction> = messages.AvailableReactions;
```

## Result type

`messages.AvailableReactions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — |  |
| reactions | Vector<AvailableReaction> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesAvailableReactions
```

Public access: `miniproto.raw.types.MessagesAvailableReactions`.

## Result family

[`messages.AvailableReactions`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-available-reactions.md)

## Relationships

- Result family: [`messages.AvailableReactions`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-available-reactions.md)
- Related constructors: [`messages.availableReactionsNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/available-reactions-not-modified.md)
- Returned by: [`messages.getAvailableReactions()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-available-reactions.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
