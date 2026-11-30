---
title: "BOT_RESPONSE_TIMEOUT"
description: "A timeout occurred while fetching data from the bot."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BOT_RESPONSE_TIMEOUT"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
schema_source: "tdlib"
---

# `BOT_RESPONSE_TIMEOUT`

A timeout occurred while fetching data from the bot.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.getBotCallbackAnswer`](/reference/telegram/functions/messages/get-bot-callback-answer/), [`messages.getInlineBotResults`](/reference/telegram/functions/messages/get-inline-bot-results/)

## Python error class

```python
from miniproto.errors import BotResponseTimeout
```

Public access: `miniproto.errors.BotResponseTimeout`.

## Provenance

- structural source: `tdlib`
- RPC error source: https://core.telegram.org/api/errors
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
