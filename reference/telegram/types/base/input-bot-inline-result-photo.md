# inputBotInlineResultPhoto

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-photo/

## Signature

```tl
inputBotInlineResultPhoto#a8d864a7 id:string type:string photo:InputPhoto send_message:InputBotInlineMessage = InputBotInlineResult;
```

## Result type

`InputBotInlineResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | string | — | — |  |
| type | string | — | — |  |
| photo | InputPhoto | — | — |  |
| send_message | InputBotInlineMessage | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputBotInlineResultPhoto
```

Public access: `miniproto.raw.types.InputBotInlineResultPhoto`.

## Result family

[`InputBotInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-bot-inline-result.md)

## Relationships

- Result family: [`InputBotInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-bot-inline-result.md)
- Related constructors: [`inputBotInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result.md), [`inputBotInlineResultDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-document.md), [`inputBotInlineResultGame`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-game.md)
- Accepted by: [`messages.savePreparedInlineMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-prepared-inline-message.md), [`messages.sendWebViewResultMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-web-view-result-message.md), [`messages.setBotGuestChatResult()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-bot-guest-chat-result.md), [`messages.setInlineBotResults()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-inline-bot-results.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
