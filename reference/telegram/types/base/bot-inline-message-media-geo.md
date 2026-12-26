# botInlineMessageMediaGeo

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-geo/

## Signature

```tl
botInlineMessageMediaGeo#051846fd flags:# geo:GeoPoint heading:flags.0?int period:flags.1?int proximity_notification_radius:flags.3?int reply_markup:flags.2?ReplyMarkup = BotInlineMessage;
```

## Result type

`BotInlineMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| geo | GeoPoint | — | — |  |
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
from miniproto.raw.types import BotInlineMessageMediaGeo
```

Public access: `miniproto.raw.types.BotInlineMessageMediaGeo`.

## Result family

[`BotInlineMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-inline-message.md)

## Relationships

- Result family: [`BotInlineMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-inline-message.md)
- Related constructors: [`botInlineMessageMediaAuto`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-auto.md), [`botInlineMessageMediaContact`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-contact.md), [`botInlineMessageMediaInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-invoice.md), [`botInlineMessageMediaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-venue.md), [`botInlineMessageMediaWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-web-page.md), [`botInlineMessageRichMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-rich-message.md), [`botInlineMessageText`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-text.md), [`botInlineMessageWidget`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-widget.md)
- Accepted by: [`botInlineMediaResult`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-media-result.md), [`botInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-result.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
