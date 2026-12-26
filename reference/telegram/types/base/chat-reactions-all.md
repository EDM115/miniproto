# chatReactionsAll

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/chat-reactions-all/

## Signature

```tl
chatReactionsAll#52928bca flags:# allow_custom:flags.0?true = ChatReactions;
```

## Result type

`ChatReactions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| allow_custom | flags.0?true | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| allow_custom | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ChatReactionsAll
```

Public access: `miniproto.raw.types.ChatReactionsAll`.

## Result family

[`ChatReactions`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-reactions.md)

## Relationships

- Result family: [`ChatReactions`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-reactions.md)
- Related constructors: [`chatReactionsNone`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-reactions-none.md), [`chatReactionsSome`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-reactions-some.md)
- Accepted by: [`messages.setChatAvailableReactions()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-chat-available-reactions.md), [`channelAdminLogEventActionChangeAvailableReactions`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-change-available-reactions.md), [`channelFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-full.md), [`chatFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-full.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
