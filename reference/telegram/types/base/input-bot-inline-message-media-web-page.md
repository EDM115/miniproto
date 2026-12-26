# inputBotInlineMessageMediaWebPage

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-web-page/

## Signature

```tl
inputBotInlineMessageMediaWebPage#bddcc510 flags:# invert_media:flags.3?true force_large_media:flags.4?true force_small_media:flags.5?true optional:flags.6?true message:string entities:flags.1?Vector<MessageEntity> url:string reply_markup:flags.2?ReplyMarkup = InputBotInlineMessage;
```

## Result type

`InputBotInlineMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| invert_media | flags.3?true | flags.3 | — |  |
| force_large_media | flags.4?true | flags.4 | — |  |
| force_small_media | flags.5?true | flags.5 | — |  |
| optional | flags.6?true | flags.6 | — |  |
| message | string | — | — |  |
| entities | flags.1?Vector<MessageEntity> | flags.1 | — |  |
| url | string | — | — |  |
| reply_markup | flags.2?ReplyMarkup | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| invert_media | 3 | Controlled by `flags`; present when this bit is set. |
| force_large_media | 4 | Controlled by `flags`; present when this bit is set. |
| force_small_media | 5 | Controlled by `flags`; present when this bit is set. |
| optional | 6 | Controlled by `flags`; present when this bit is set. |
| entities | 1 | Controlled by `flags`; present when this bit is set. |
| reply_markup | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputBotInlineMessageMediaWebPage
```

Public access: `miniproto.raw.types.InputBotInlineMessageMediaWebPage`.

## Result family

[`InputBotInlineMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-bot-inline-message.md)

## Relationships

- Result family: [`InputBotInlineMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-bot-inline-message.md)
- Related constructors: [`inputBotInlineMessageGame`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-game.md), [`inputBotInlineMessageMediaAuto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-auto.md), [`inputBotInlineMessageMediaContact`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-contact.md), [`inputBotInlineMessageMediaGeo`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-geo.md), [`inputBotInlineMessageMediaInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-invoice.md), [`inputBotInlineMessageMediaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-venue.md), [`inputBotInlineMessageRichMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-rich-message.md), [`inputBotInlineMessageText`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-text.md), [`inputBotInlineMessageWidget`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-widget.md), [`inputBotInlineMessageWidgetId`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-widget-id.md)
- Accepted by: [`inputBotInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result.md), [`inputBotInlineResultDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-document.md), [`inputBotInlineResultGame`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-game.md), [`inputBotInlineResultPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-photo.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
