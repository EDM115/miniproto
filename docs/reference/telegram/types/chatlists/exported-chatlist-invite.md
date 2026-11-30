---
title: "chatlists.exportedChatlistInvite"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "chatlists.exportedChatlistInvite"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "chatlists"
schema_source: "tdlib"
constructor_id: "0x10e6e3a6"
---

# `chatlists.exportedChatlistInvite`

No description provided by the pinned schema.

## Signature

```tl
chatlists.exportedChatlistInvite#10e6e3a6 filter:DialogFilter invite:ExportedChatlistInvite = chatlists.ExportedChatlistInvite;
```

## Result type

`chatlists.ExportedChatlistInvite`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| filter | DialogFilter | — | — | No description provided by the pinned schema. |
| invite | ExportedChatlistInvite | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import ChatlistsExportedChatlistInvite
```

Public access: `miniproto.raw.types.ChatlistsExportedChatlistInvite`.

## Class reference

```python
from miniproto.raw.types import ChatlistsExportedChatlistInvite

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = ChatlistsExportedChatlistInvite
```

## Result family

[`chatlists.ExportedChatlistInvite`](/reference/telegram/types/results/chatlists-exported-chatlist-invite/)

## Relationships

- Result family: [`chatlists.ExportedChatlistInvite`](/reference/telegram/types/results/chatlists-exported-chatlist-invite/)
- Returned by: [`chatlists.exportChatlistInvite`](/reference/telegram/functions/chatlists/export-chatlist-invite/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
