# inputBotInlineResult

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result/

## Signature

```tl
inputBotInlineResult#88bf9319 flags:# id:string type:string title:flags.1?string description:flags.2?string url:flags.3?string thumb:flags.4?InputWebDocument content:flags.5?InputWebDocument send_message:InputBotInlineMessage = InputBotInlineResult;
```

## Result type

`InputBotInlineResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| id | string | — | — |  |
| type | string | — | — |  |
| title | flags.1?string | flags.1 | — |  |
| description | flags.2?string | flags.2 | — |  |
| url | flags.3?string | flags.3 | — |  |
| thumb | flags.4?InputWebDocument | flags.4 | — |  |
| content | flags.5?InputWebDocument | flags.5 | — |  |
| send_message | InputBotInlineMessage | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| title | 1 | Controlled by `flags`; present when this bit is set. |
| description | 2 | Controlled by `flags`; present when this bit is set. |
| url | 3 | Controlled by `flags`; present when this bit is set. |
| thumb | 4 | Controlled by `flags`; present when this bit is set. |
| content | 5 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputBotInlineResult
```

Public access: `miniproto.raw.types.InputBotInlineResult`.

## Result family

[`InputBotInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-bot-inline-result.md)

## Relationships

- Result family: [`InputBotInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-bot-inline-result.md)
- Related constructors: [`inputBotInlineResultDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-document.md), [`inputBotInlineResultGame`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-game.md), [`inputBotInlineResultPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-photo.md)
- Accepted by: [`messages.savePreparedInlineMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-prepared-inline-message.md), [`messages.sendWebViewResultMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-web-view-result-message.md), [`messages.setBotGuestChatResult()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-bot-guest-chat-result.md), [`messages.setInlineBotResults()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-inline-bot-results.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
