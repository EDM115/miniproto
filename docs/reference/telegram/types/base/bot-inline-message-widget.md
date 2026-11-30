---
title: "botInlineMessageWidget"
description: "Telegram type botInlineMessageWidget returning BotInlineMessage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "botInlineMessageWidget"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xbaa17834"
---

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

[`BotInlineMessage`](/reference/telegram/types/results/bot-inline-message/)

## Relationships

- Result family: [`BotInlineMessage`](/reference/telegram/types/results/bot-inline-message/)
- Related constructors: [`botInlineMessageMediaAuto`](/reference/telegram/types/base/bot-inline-message-media-auto/), [`botInlineMessageMediaContact`](/reference/telegram/types/base/bot-inline-message-media-contact/), [`botInlineMessageMediaGeo`](/reference/telegram/types/base/bot-inline-message-media-geo/), [`botInlineMessageMediaInvoice`](/reference/telegram/types/base/bot-inline-message-media-invoice/), [`botInlineMessageMediaVenue`](/reference/telegram/types/base/bot-inline-message-media-venue/), [`botInlineMessageMediaWebPage`](/reference/telegram/types/base/bot-inline-message-media-web-page/), [`botInlineMessageRichMessage`](/reference/telegram/types/base/bot-inline-message-rich-message/), [`botInlineMessageText`](/reference/telegram/types/base/bot-inline-message-text/)
- Accepted by: [`botInlineMediaResult`](/reference/telegram/types/base/bot-inline-media-result/), [`botInlineResult`](/reference/telegram/types/base/bot-inline-result/)

[Schema sources](/reference/telegram/#provenance)
