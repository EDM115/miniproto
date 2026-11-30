---
title: "BOT_INLINE_DISABLED"
description: "This bot can't be used in inline mode."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BOT_INLINE_DISABLED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
schema_source: "tdlib"
---

# `BOT_INLINE_DISABLED`

This bot can't be used in inline mode.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.getInlineBotResults`](/reference/telegram/functions/messages/get-inline-bot-results/)

## Python error class

```python
from miniproto.errors import BotInlineDisabled
```

Public access: `miniproto.errors.BotInlineDisabled`.

## Provenance

- structural source: `tdlib`
- RPC error source: https://core.telegram.org/api/errors
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
