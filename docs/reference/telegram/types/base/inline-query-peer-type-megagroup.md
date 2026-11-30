---
title: "inlineQueryPeerTypeMegagroup"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inlineQueryPeerTypeMegagroup"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x5ec4be43"
---

# `inlineQueryPeerTypeMegagroup`

No description provided by the pinned schema.

## Signature

```tl
inlineQueryPeerTypeMegagroup#5ec4be43 = InlineQueryPeerType;
```

## Result type

`InlineQueryPeerType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import InlineQueryPeerTypeMegagroup
```

Public access: `miniproto.raw.types.InlineQueryPeerTypeMegagroup`.

## Class reference

```python
from miniproto.raw.types import InlineQueryPeerTypeMegagroup

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = InlineQueryPeerTypeMegagroup
```

## Result family

[`InlineQueryPeerType`](/reference/telegram/types/results/inline-query-peer-type/)

## Relationships

- Result family: [`InlineQueryPeerType`](/reference/telegram/types/results/inline-query-peer-type/)
- Related constructors: [`inlineQueryPeerTypeBotPM`](/reference/telegram/types/base/inline-query-peer-type-bot-pm/), [`inlineQueryPeerTypeBroadcast`](/reference/telegram/types/base/inline-query-peer-type-broadcast/), [`inlineQueryPeerTypeChat`](/reference/telegram/types/base/inline-query-peer-type-chat/), [`inlineQueryPeerTypePM`](/reference/telegram/types/base/inline-query-peer-type-pm/), [`inlineQueryPeerTypeSameBotPM`](/reference/telegram/types/base/inline-query-peer-type-same-bot-pm/)
- Accepted by: [`messages.savePreparedInlineMessage`](/reference/telegram/functions/messages/save-prepared-inline-message/), [`inlineButtonTypeSwitchInline`](/reference/telegram/types/base/inline-button-type-switch-inline/), [`messages.preparedInlineMessage`](/reference/telegram/types/messages/prepared-inline-message/), [`updateBotInlineQuery`](/reference/telegram/types/base/update-bot-inline-query/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
