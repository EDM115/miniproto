# joinChatBotResultWebView

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/join-chat-bot-result-web-view/

## Signature

```tl
joinChatBotResultWebView#d6e3b813 url:string = JoinChatBotResult;
```

## Result type

`JoinChatBotResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| url | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import JoinChatBotResultWebView
```

Public access: `miniproto.raw.types.JoinChatBotResultWebView`.

## Result family

[`JoinChatBotResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/join-chat-bot-result.md)

## Relationships

- Result family: [`JoinChatBotResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/join-chat-bot-result.md)
- Related constructors: [`joinChatBotResultApproved`](https://edm115.github.io/miniproto/reference/telegram/types/base/join-chat-bot-result-approved.md), [`joinChatBotResultDeclined`](https://edm115.github.io/miniproto/reference/telegram/types/base/join-chat-bot-result-declined.md), [`joinChatBotResultQueued`](https://edm115.github.io/miniproto/reference/telegram/types/base/join-chat-bot-result-queued.md)
- Accepted by: [`bots.setJoinChatResults()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/set-join-chat-results.md), [`updateJoinChatWebViewDecision`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-join-chat-web-view-decision.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
