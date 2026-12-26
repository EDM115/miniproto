# inputBotInlineMessageMediaGeo

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-geo/

## Signature

```tl
inputBotInlineMessageMediaGeo#96929a85 flags:# geo_point:InputGeoPoint heading:flags.0?int period:flags.1?int proximity_notification_radius:flags.3?int reply_markup:flags.2?ReplyMarkup = InputBotInlineMessage;
```

## Result type

`InputBotInlineMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| geo_point | InputGeoPoint | — | — |  |
| heading | flags.0?int | flags.0 | — |  |
| period | flags.1?int | flags.1 | — |  |
| proximity_notification_radius | flags.3?int | flags.3 | — |  |
| reply_markup | flags.2?ReplyMarkup | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| heading | 0 | Controlled by `flags`; present when this bit is set. |
| period | 1 | Controlled by `flags`; present when this bit is set. |
| proximity_notification_radius | 3 | Controlled by `flags`; present when this bit is set. |
| reply_markup | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputBotInlineMessageMediaGeo
```

Public access: `miniproto.raw.types.InputBotInlineMessageMediaGeo`.

## Result family

[`InputBotInlineMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-bot-inline-message.md)

## Relationships

- Result family: [`InputBotInlineMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-bot-inline-message.md)
- Related constructors: [`inputBotInlineMessageGame`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-game.md), [`inputBotInlineMessageMediaAuto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-auto.md), [`inputBotInlineMessageMediaContact`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-contact.md), [`inputBotInlineMessageMediaInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-invoice.md), [`inputBotInlineMessageMediaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-venue.md), [`inputBotInlineMessageMediaWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-web-page.md), [`inputBotInlineMessageRichMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-rich-message.md), [`inputBotInlineMessageText`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-text.md), [`inputBotInlineMessageWidget`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-widget.md), [`inputBotInlineMessageWidgetId`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-widget-id.md)
- Accepted by: [`inputBotInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result.md), [`inputBotInlineResultDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-document.md), [`inputBotInlineResultGame`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-game.md), [`inputBotInlineResultPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-photo.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
