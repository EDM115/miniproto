# replyKeyboardForceReply

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/reply-keyboard-force-reply/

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

[`ReplyMarkup`](https://edm115.github.io/miniproto/reference/telegram/types/results/reply-markup.md)

## Relationships

- Result family: [`ReplyMarkup`](https://edm115.github.io/miniproto/reference/telegram/types/results/reply-markup.md)
- Related constructors: [`replyInlineMarkup`](https://edm115.github.io/miniproto/reference/telegram/types/base/reply-inline-markup.md), [`replyKeyboardHide`](https://edm115.github.io/miniproto/reference/telegram/types/base/reply-keyboard-hide.md), [`replyKeyboardMarkup`](https://edm115.github.io/miniproto/reference/telegram/types/base/reply-keyboard-markup.md)
- Accepted by: [`ephemeral.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/ephemeral/edit-message.md), [`ephemeral.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/ephemeral/send-message.md), [`messages.editInlineBotMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-inline-bot-message.md), [`messages.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-message.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`botInlineMessageMediaAuto`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-auto.md), [`botInlineMessageMediaContact`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-contact.md), [`botInlineMessageMediaGeo`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-geo.md), [`botInlineMessageMediaInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-invoice.md), [`botInlineMessageMediaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-venue.md), [`botInlineMessageMediaWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-web-page.md), [`botInlineMessageRichMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-rich-message.md), [`botInlineMessageText`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-text.md), [`botInlineMessageWidget`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-widget.md), [`ephemeralMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/ephemeral-message.md), [`inputBotInlineMessageGame`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-game.md), [`inputBotInlineMessageMediaAuto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-auto.md), [`inputBotInlineMessageMediaContact`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-contact.md), [`inputBotInlineMessageMediaGeo`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-geo.md), [`inputBotInlineMessageMediaInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-invoice.md), [`inputBotInlineMessageMediaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-venue.md), [`inputBotInlineMessageMediaWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-web-page.md), [`inputBotInlineMessageRichMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-rich-message.md), [`inputBotInlineMessageText`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-text.md), [`inputBotInlineMessageWidget`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-widget.md), [`inputBotInlineMessageWidgetId`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-widget-id.md), [`message`](https://edm115.github.io/miniproto/reference/telegram/types/base/message.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
