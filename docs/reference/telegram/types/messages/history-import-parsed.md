---
title: "messages.historyImportParsed"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.historyImportParsed"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
schema_source: "tdlib"
constructor_id: "0x5e0fb7b9"
---

# `messages.historyImportParsed`

No description provided by the pinned schema.

## Signature

```tl
messages.historyImportParsed#5e0fb7b9 flags:# pm:flags.0?true group:flags.1?true title:flags.2?string = messages.HistoryImportParsed;
```

## Result type

`messages.HistoryImportParsed`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| pm | flags.0?true | flags.0 | — | No description provided by the pinned schema. |
| group | flags.1?true | flags.1 | — | No description provided by the pinned schema. |
| title | flags.2?string | flags.2 | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| pm | 0 | Controlled by `flags`; present when this bit is set. |
| group | 1 | Controlled by `flags`; present when this bit is set. |
| title | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesHistoryImportParsed
```

Public access: `miniproto.raw.types.MessagesHistoryImportParsed`.

## Class reference

```python
from miniproto.raw.types import MessagesHistoryImportParsed

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = MessagesHistoryImportParsed
```

## Result family

[`messages.HistoryImportParsed`](/reference/telegram/types/results/messages-history-import-parsed/)

## Relationships

- Result family: [`messages.HistoryImportParsed`](/reference/telegram/types/results/messages-history-import-parsed/)
- Returned by: [`messages.checkHistoryImport`](/reference/telegram/functions/messages/check-history-import/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
