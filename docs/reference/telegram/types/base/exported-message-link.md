---
title: "exportedMessageLink"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "exportedMessageLink"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x5dab1af4"
---

# `exportedMessageLink`

No description provided by the pinned schema.

## Signature

```tl
exportedMessageLink#5dab1af4 link:string html:string = ExportedMessageLink;
```

## Result type

`ExportedMessageLink`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| link | string | — | — | No description provided by the pinned schema. |
| html | string | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import ExportedMessageLink
```

Public access: `miniproto.raw.types.ExportedMessageLink`.

## Class reference

```python
from miniproto.raw.types import ExportedMessageLink

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = ExportedMessageLink
```

## Result family

[`ExportedMessageLink`](/reference/telegram/types/results/exported-message-link/)

## Relationships

- Result family: [`ExportedMessageLink`](/reference/telegram/types/results/exported-message-link/)
- Returned by: [`channels.exportMessageLink`](/reference/telegram/functions/channels/export-message-link/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
