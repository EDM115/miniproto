---
title: "replyKeyboardMarkup"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "replyKeyboardMarkup"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x85dd99d1"
---

# `replyKeyboardMarkup`

No description provided by the pinned schema.

## Signature

```tl
replyKeyboardMarkup#85dd99d1 flags:# resize:flags.0?true single_use:flags.1?true selective:flags.2?true persistent:flags.4?true force_reply:flags.5?true rows:Vector<KeyboardButtonRow> placeholder:flags.3?string = ReplyMarkup;
```

## Result type

`ReplyMarkup`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| resize | flags.0?true | flags.0 | — | No description provided by the pinned schema. |
| single_use | flags.1?true | flags.1 | — | No description provided by the pinned schema. |
| selective | flags.2?true | flags.2 | — | No description provided by the pinned schema. |
| persistent | flags.4?true | flags.4 | — | No description provided by the pinned schema. |
| force_reply | flags.5?true | flags.5 | — | No description provided by the pinned schema. |
| rows | Vector<KeyboardButtonRow> | — | — | No description provided by the pinned schema. |
| placeholder | flags.3?string | flags.3 | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| resize | 0 | Controlled by `flags`; present when this bit is set. |
| single_use | 1 | Controlled by `flags`; present when this bit is set. |
| selective | 2 | Controlled by `flags`; present when this bit is set. |
| persistent | 4 | Controlled by `flags`; present when this bit is set. |
| force_reply | 5 | Controlled by `flags`; present when this bit is set. |
| placeholder | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ReplyKeyboardMarkup
```

Public access: `miniproto.raw.types.ReplyKeyboardMarkup`.

## Class reference

```python
from miniproto.raw.types import ReplyKeyboardMarkup

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = ReplyKeyboardMarkup
```

## Result family

[`ReplyMarkup`](/reference/telegram/types/results/reply-markup/)

## Relationships

- Result family: [`ReplyMarkup`](/reference/telegram/types/results/reply-markup/)
- Related constructors: [`replyInlineMarkup`](/reference/telegram/types/base/reply-inline-markup/), [`replyKeyboardForceReply`](/reference/telegram/types/base/reply-keyboard-force-reply/), [`replyKeyboardHide`](/reference/telegram/types/base/reply-keyboard-hide/)
- Accepted by: [`ephemeral.editMessage`](/reference/telegram/functions/ephemeral/edit-message/), [`ephemeral.sendMessage`](/reference/telegram/functions/ephemeral/send-message/), [`messages.editInlineBotMessage`](/reference/telegram/functions/messages/edit-inline-bot-message/), [`messages.editMessage`](/reference/telegram/functions/messages/edit-message/), [`messages.sendMedia`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage`](/reference/telegram/functions/messages/send-message/), [`botInlineMessageMediaAuto`](/reference/telegram/types/base/bot-inline-message-media-auto/), [`botInlineMessageMediaContact`](/reference/telegram/types/base/bot-inline-message-media-contact/), [`botInlineMessageMediaGeo`](/reference/telegram/types/base/bot-inline-message-media-geo/), [`botInlineMessageMediaInvoice`](/reference/telegram/types/base/bot-inline-message-media-invoice/), [`botInlineMessageMediaVenue`](/reference/telegram/types/base/bot-inline-message-media-venue/), [`botInlineMessageMediaWebPage`](/reference/telegram/types/base/bot-inline-message-media-web-page/), [`botInlineMessageRichMessage`](/reference/telegram/types/base/bot-inline-message-rich-message/), [`botInlineMessageText`](/reference/telegram/types/base/bot-inline-message-text/), [`botInlineMessageWidget`](/reference/telegram/types/base/bot-inline-message-widget/), [`ephemeralMessage`](/reference/telegram/types/base/ephemeral-message/), [`inputBotInlineMessageGame`](/reference/telegram/types/base/input-bot-inline-message-game/), [`inputBotInlineMessageMediaAuto`](/reference/telegram/types/base/input-bot-inline-message-media-auto/), [`inputBotInlineMessageMediaContact`](/reference/telegram/types/base/input-bot-inline-message-media-contact/), [`inputBotInlineMessageMediaGeo`](/reference/telegram/types/base/input-bot-inline-message-media-geo/), [`inputBotInlineMessageMediaInvoice`](/reference/telegram/types/base/input-bot-inline-message-media-invoice/), [`inputBotInlineMessageMediaVenue`](/reference/telegram/types/base/input-bot-inline-message-media-venue/), [`inputBotInlineMessageMediaWebPage`](/reference/telegram/types/base/input-bot-inline-message-media-web-page/), [`inputBotInlineMessageRichMessage`](/reference/telegram/types/base/input-bot-inline-message-rich-message/), [`inputBotInlineMessageText`](/reference/telegram/types/base/input-bot-inline-message-text/), [`inputBotInlineMessageWidget`](/reference/telegram/types/base/input-bot-inline-message-widget/), [`inputBotInlineMessageWidgetId`](/reference/telegram/types/base/input-bot-inline-message-widget-id/), [`message`](/reference/telegram/types/base/message/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
