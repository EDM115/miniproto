# inputBotInlineMessageRichMessage

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-rich-message/

## Signature

```tl
inputBotInlineMessageRichMessage#b43df56c flags:# reply_markup:flags.2?ReplyMarkup rich_message:InputRichMessage = InputBotInlineMessage;
```

## Result type

`InputBotInlineMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| reply_markup | flags.2?ReplyMarkup | flags.2 | — |  |
| rich_message | InputRichMessage | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| reply_markup | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputBotInlineMessageRichMessage
```

Public access: `miniproto.raw.types.InputBotInlineMessageRichMessage`.

## Result family

[`InputBotInlineMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-bot-inline-message.md)

## Relationships

- Result family: [`InputBotInlineMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-bot-inline-message.md)
- Related constructors: [`inputBotInlineMessageGame`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-game.md), [`inputBotInlineMessageMediaAuto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-auto.md), [`inputBotInlineMessageMediaContact`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-contact.md), [`inputBotInlineMessageMediaGeo`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-geo.md), [`inputBotInlineMessageMediaInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-invoice.md), [`inputBotInlineMessageMediaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-venue.md), [`inputBotInlineMessageMediaWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-web-page.md), [`inputBotInlineMessageText`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-text.md), [`inputBotInlineMessageWidget`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-widget.md), [`inputBotInlineMessageWidgetId`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-widget-id.md)
- Accepted by: [`inputBotInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result.md), [`inputBotInlineResultDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-document.md), [`inputBotInlineResultGame`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-game.md), [`inputBotInlineResultPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-photo.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
