# botInlineMessageWidget

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-widget/

## Signature

```tl
botInlineMessageWidget#baa17834 flags:# invert_media:flags.5?true width:int height:int payload:bytes public_data:flags.0?string public_data_hash:flags.0?long chat_data:flags.1?string reply_markup:flags.2?ReplyMarkup widget_id:flags.3?long message:string entities:flags.4?Vector<MessageEntity> = BotInlineMessage;
```

## Result type

`BotInlineMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| invert_media | flags.5?true | flags.5 | — |  |
| width | int | — | — |  |
| height | int | — | — |  |
| payload | bytes | — | — |  |
| public_data | flags.0?string | flags.0 | — |  |
| public_data_hash | flags.0?long | flags.0 | — |  |
| chat_data | flags.1?string | flags.1 | — |  |
| reply_markup | flags.2?ReplyMarkup | flags.2 | — |  |
| widget_id | flags.3?long | flags.3 | — |  |
| message | string | — | — |  |
| entities | flags.4?Vector<MessageEntity> | flags.4 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| invert_media | 5 | Controlled by `flags`; present when this bit is set. |
| public_data | 0 | Controlled by `flags`; present when this bit is set. |
| public_data_hash | 0 | Controlled by `flags`; present when this bit is set. |
| chat_data | 1 | Controlled by `flags`; present when this bit is set. |
| reply_markup | 2 | Controlled by `flags`; present when this bit is set. |
| widget_id | 3 | Controlled by `flags`; present when this bit is set. |
| entities | 4 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BotInlineMessageWidget
```

Public access: `miniproto.raw.types.BotInlineMessageWidget`.

## Result family

[`BotInlineMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-inline-message.md)

## Relationships

- Result family: [`BotInlineMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-inline-message.md)
- Related constructors: [`botInlineMessageMediaAuto`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-auto.md), [`botInlineMessageMediaContact`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-contact.md), [`botInlineMessageMediaGeo`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-geo.md), [`botInlineMessageMediaInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-invoice.md), [`botInlineMessageMediaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-venue.md), [`botInlineMessageMediaWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-web-page.md), [`botInlineMessageRichMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-rich-message.md), [`botInlineMessageText`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-text.md)
- Accepted by: [`botInlineMediaResult`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-media-result.md), [`botInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-result.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
