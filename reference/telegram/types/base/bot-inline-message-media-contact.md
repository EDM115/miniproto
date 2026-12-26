# botInlineMessageMediaContact

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-contact/

## Signature

```tl
botInlineMessageMediaContact#18d1cdc2 flags:# phone_number:string first_name:string last_name:string vcard:string reply_markup:flags.2?ReplyMarkup = BotInlineMessage;
```

## Result type

`BotInlineMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| phone_number | string | — | — |  |
| first_name | string | — | — |  |
| last_name | string | — | — |  |
| vcard | string | — | — |  |
| reply_markup | flags.2?ReplyMarkup | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| reply_markup | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BotInlineMessageMediaContact
```

Public access: `miniproto.raw.types.BotInlineMessageMediaContact`.

## Result family

[`BotInlineMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-inline-message.md)

## Relationships

- Result family: [`BotInlineMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-inline-message.md)
- Related constructors: [`botInlineMessageMediaAuto`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-auto.md), [`botInlineMessageMediaGeo`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-geo.md), [`botInlineMessageMediaInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-invoice.md), [`botInlineMessageMediaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-venue.md), [`botInlineMessageMediaWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-web-page.md), [`botInlineMessageRichMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-rich-message.md), [`botInlineMessageText`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-text.md), [`botInlineMessageWidget`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-widget.md)
- Accepted by: [`botInlineMediaResult`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-media-result.md), [`botInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-result.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
