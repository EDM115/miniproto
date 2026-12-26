# inputBotInlineResultGame

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-game/

## Signature

```tl
inputBotInlineResultGame#4fa417f2 id:string short_name:string send_message:InputBotInlineMessage = InputBotInlineResult;
```

## Result type

`InputBotInlineResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | string | — | — |  |
| short_name | string | — | — |  |
| send_message | InputBotInlineMessage | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputBotInlineResultGame
```

Public access: `miniproto.raw.types.InputBotInlineResultGame`.

## Result family

[`InputBotInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-bot-inline-result.md)

## Relationships

- Result family: [`InputBotInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-bot-inline-result.md)
- Related constructors: [`inputBotInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result.md), [`inputBotInlineResultDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-document.md), [`inputBotInlineResultPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-photo.md)
- Accepted by: [`messages.savePreparedInlineMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-prepared-inline-message.md), [`messages.sendWebViewResultMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-web-view-result-message.md), [`messages.setBotGuestChatResult()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-bot-guest-chat-result.md), [`messages.setInlineBotResults()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-inline-bot-results.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
