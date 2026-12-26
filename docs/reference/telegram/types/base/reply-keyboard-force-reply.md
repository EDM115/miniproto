---
title: "replyKeyboardForceReply"
description: "Telegram type replyKeyboardForceReply returning ReplyMarkup."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "replyKeyboardForceReply"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x86b40b08"
---

## Signature

```tl
replyKeyboardForceReply#86b40b08 flags:# single_use:flags.1?true selective:flags.2?true placeholder:flags.3?string = ReplyMarkup;
```

## Result type

`ReplyMarkup`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| single_use | flags.1?true | flags.1 | — |  |
| selective | flags.2?true | flags.2 | — |  |
| placeholder | flags.3?string | flags.3 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| single_use | 1 | Controlled by `flags`; present when this bit is set. |
| selective | 2 | Controlled by `flags`; present when this bit is set. |
| placeholder | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ReplyKeyboardForceReply
```

Public access: `miniproto.raw.types.ReplyKeyboardForceReply`.

## Result family

[`ReplyMarkup`](/reference/telegram/types/results/reply-markup/)

## Relationships

- Result family: [`ReplyMarkup`](/reference/telegram/types/results/reply-markup/)
- Related constructors: [`replyInlineMarkup`](/reference/telegram/types/base/reply-inline-markup/), [`replyKeyboardHide`](/reference/telegram/types/base/reply-keyboard-hide/), [`replyKeyboardMarkup`](/reference/telegram/types/base/reply-keyboard-markup/)
- Accepted by: [`ephemeral.editMessage()`](/reference/telegram/functions/ephemeral/edit-message/), [`ephemeral.sendMessage()`](/reference/telegram/functions/ephemeral/send-message/), [`messages.editInlineBotMessage()`](/reference/telegram/functions/messages/edit-inline-bot-message/), [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`botInlineMessageMediaAuto`](/reference/telegram/types/base/bot-inline-message-media-auto/), [`botInlineMessageMediaContact`](/reference/telegram/types/base/bot-inline-message-media-contact/), [`botInlineMessageMediaGeo`](/reference/telegram/types/base/bot-inline-message-media-geo/), [`botInlineMessageMediaInvoice`](/reference/telegram/types/base/bot-inline-message-media-invoice/), [`botInlineMessageMediaVenue`](/reference/telegram/types/base/bot-inline-message-media-venue/), [`botInlineMessageMediaWebPage`](/reference/telegram/types/base/bot-inline-message-media-web-page/), [`botInlineMessageRichMessage`](/reference/telegram/types/base/bot-inline-message-rich-message/), [`botInlineMessageText`](/reference/telegram/types/base/bot-inline-message-text/), [`botInlineMessageWidget`](/reference/telegram/types/base/bot-inline-message-widget/), [`ephemeralMessage`](/reference/telegram/types/base/ephemeral-message/), [`inputBotInlineMessageGame`](/reference/telegram/types/base/input-bot-inline-message-game/), [`inputBotInlineMessageMediaAuto`](/reference/telegram/types/base/input-bot-inline-message-media-auto/), [`inputBotInlineMessageMediaContact`](/reference/telegram/types/base/input-bot-inline-message-media-contact/), [`inputBotInlineMessageMediaGeo`](/reference/telegram/types/base/input-bot-inline-message-media-geo/), [`inputBotInlineMessageMediaInvoice`](/reference/telegram/types/base/input-bot-inline-message-media-invoice/), [`inputBotInlineMessageMediaVenue`](/reference/telegram/types/base/input-bot-inline-message-media-venue/), [`inputBotInlineMessageMediaWebPage`](/reference/telegram/types/base/input-bot-inline-message-media-web-page/), [`inputBotInlineMessageRichMessage`](/reference/telegram/types/base/input-bot-inline-message-rich-message/), [`inputBotInlineMessageText`](/reference/telegram/types/base/input-bot-inline-message-text/), [`inputBotInlineMessageWidget`](/reference/telegram/types/base/input-bot-inline-message-widget/), [`inputBotInlineMessageWidgetId`](/reference/telegram/types/base/input-bot-inline-message-widget-id/), [`message`](/reference/telegram/types/base/message/)

[Schema sources](/reference/telegram/#provenance)
