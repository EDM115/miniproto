---
title: "inputBotInlineMessageWidget"
description: "Telegram type inputBotInlineMessageWidget returning InputBotInlineMessage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputBotInlineMessageWidget"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xf597a3f0"
---

## Signature

```tl
inputBotInlineMessageWidget#f597a3f0 flags:# allow_queries:flags.0?true shared_widget:flags.1?true invert_media:flags.6?true width:int height:int html:string public_data:flags.2?string chat_data:flags.3?string reply_markup:flags.4?ReplyMarkup message:string entities:flags.5?Vector<MessageEntity> = InputBotInlineMessage;
```

## Result type

`InputBotInlineMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| allow_queries | flags.0?true | flags.0 | — |  |
| shared_widget | flags.1?true | flags.1 | — |  |
| invert_media | flags.6?true | flags.6 | — |  |
| width | int | — | — |  |
| height | int | — | — |  |
| html | string | — | — |  |
| public_data | flags.2?string | flags.2 | — |  |
| chat_data | flags.3?string | flags.3 | — |  |
| reply_markup | flags.4?ReplyMarkup | flags.4 | — |  |
| message | string | — | — |  |
| entities | flags.5?Vector<MessageEntity> | flags.5 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| allow_queries | 0 | Controlled by `flags`; present when this bit is set. |
| shared_widget | 1 | Controlled by `flags`; present when this bit is set. |
| invert_media | 6 | Controlled by `flags`; present when this bit is set. |
| public_data | 2 | Controlled by `flags`; present when this bit is set. |
| chat_data | 3 | Controlled by `flags`; present when this bit is set. |
| reply_markup | 4 | Controlled by `flags`; present when this bit is set. |
| entities | 5 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputBotInlineMessageWidget
```

Public access: `miniproto.raw.types.InputBotInlineMessageWidget`.

## Result family

[`InputBotInlineMessage`](/reference/telegram/types/results/input-bot-inline-message/)

## Relationships

- Result family: [`InputBotInlineMessage`](/reference/telegram/types/results/input-bot-inline-message/)
- Related constructors: [`inputBotInlineMessageGame`](/reference/telegram/types/base/input-bot-inline-message-game/), [`inputBotInlineMessageMediaAuto`](/reference/telegram/types/base/input-bot-inline-message-media-auto/), [`inputBotInlineMessageMediaContact`](/reference/telegram/types/base/input-bot-inline-message-media-contact/), [`inputBotInlineMessageMediaGeo`](/reference/telegram/types/base/input-bot-inline-message-media-geo/), [`inputBotInlineMessageMediaInvoice`](/reference/telegram/types/base/input-bot-inline-message-media-invoice/), [`inputBotInlineMessageMediaVenue`](/reference/telegram/types/base/input-bot-inline-message-media-venue/), [`inputBotInlineMessageMediaWebPage`](/reference/telegram/types/base/input-bot-inline-message-media-web-page/), [`inputBotInlineMessageRichMessage`](/reference/telegram/types/base/input-bot-inline-message-rich-message/), [`inputBotInlineMessageText`](/reference/telegram/types/base/input-bot-inline-message-text/), [`inputBotInlineMessageWidgetId`](/reference/telegram/types/base/input-bot-inline-message-widget-id/)
- Accepted by: [`inputBotInlineResult`](/reference/telegram/types/base/input-bot-inline-result/), [`inputBotInlineResultDocument`](/reference/telegram/types/base/input-bot-inline-result-document/), [`inputBotInlineResultGame`](/reference/telegram/types/base/input-bot-inline-result-game/), [`inputBotInlineResultPhoto`](/reference/telegram/types/base/input-bot-inline-result-photo/)

[Schema sources](/reference/telegram/#provenance)
