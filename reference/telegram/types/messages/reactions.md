# messages.reactions

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/reactions/

## Signature

```tl
messages.reactions#eafdf716 hash:long reactions:Vector<Reaction> = messages.Reactions;
```

## Result type

`messages.Reactions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| reactions | Vector<Reaction> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesReactions
```

Public access: `miniproto.raw.types.MessagesReactions`.

## Result family

[`messages.Reactions`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-reactions.md)

## Relationships

- Result family: [`messages.Reactions`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-reactions.md)
- Related constructors: [`messages.reactionsNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/reactions-not-modified.md)
- Returned by: [`messages.getDefaultTagReactions()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-default-tag-reactions.md), [`messages.getRecentReactions()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-recent-reactions.md), [`messages.getTopReactions()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-top-reactions.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
