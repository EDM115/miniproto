# botInlineMessageMediaInvoice

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-invoice/

## Signature

```tl
botInlineMessageMediaInvoice#354a9b09 flags:# shipping_address_requested:flags.1?true test:flags.3?true title:string description:string photo:flags.0?WebDocument currency:string total_amount:long reply_markup:flags.2?ReplyMarkup = BotInlineMessage;
```

## Result type

`BotInlineMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| shipping_address_requested | flags.1?true | flags.1 | — |  |
| test | flags.3?true | flags.3 | — |  |
| title | string | — | — |  |
| description | string | — | — |  |
| photo | flags.0?WebDocument | flags.0 | — |  |
| currency | string | — | — |  |
| total_amount | long | — | — |  |
| reply_markup | flags.2?ReplyMarkup | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| shipping_address_requested | 1 | Controlled by `flags`; present when this bit is set. |
| test | 3 | Controlled by `flags`; present when this bit is set. |
| photo | 0 | Controlled by `flags`; present when this bit is set. |
| reply_markup | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BotInlineMessageMediaInvoice
```

Public access: `miniproto.raw.types.BotInlineMessageMediaInvoice`.

## Result family

[`BotInlineMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-inline-message.md)

## Relationships

- Result family: [`BotInlineMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-inline-message.md)
- Related constructors: [`botInlineMessageMediaAuto`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-auto.md), [`botInlineMessageMediaContact`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-contact.md), [`botInlineMessageMediaGeo`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-geo.md), [`botInlineMessageMediaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-venue.md), [`botInlineMessageMediaWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-web-page.md), [`botInlineMessageRichMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-rich-message.md), [`botInlineMessageText`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-text.md), [`botInlineMessageWidget`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-widget.md)
- Accepted by: [`botInlineMediaResult`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-media-result.md), [`botInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-result.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
