# chatReactionsSome

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/chat-reactions-some/

## Signature

```tl
chatReactionsSome#661d4037 reactions:Vector<Reaction> = ChatReactions;
```

## Result type

`ChatReactions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| reactions | Vector<Reaction> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChatReactionsSome
```

Public access: `miniproto.raw.types.ChatReactionsSome`.

## Result family

[`ChatReactions`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-reactions.md)

## Relationships

- Result family: [`ChatReactions`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-reactions.md)
- Related constructors: [`chatReactionsAll`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-reactions-all.md), [`chatReactionsNone`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-reactions-none.md)
- Accepted by: [`messages.setChatAvailableReactions()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-chat-available-reactions.md), [`channelAdminLogEventActionChangeAvailableReactions`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-change-available-reactions.md), [`channelFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-full.md), [`chatFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-full.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
