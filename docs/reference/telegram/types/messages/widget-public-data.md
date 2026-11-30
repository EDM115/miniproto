---
title: "messages.widgetPublicData"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.widgetPublicData"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
schema_source: "tdlib"
constructor_id: "0x04493bff"
---

# `messages.widgetPublicData`

No description provided by the pinned schema.

## Signature

```tl
messages.widgetPublicData#04493bff hash:long data:string period:int = messages.WidgetPublicData;
```

## Result type

`messages.WidgetPublicData`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — | No description provided by the pinned schema. |
| data | string | — | — | No description provided by the pinned schema. |
| period | int | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import MessagesWidgetPublicData
```

Public access: `miniproto.raw.types.MessagesWidgetPublicData`.

## Class reference

```python
from miniproto.raw.types import MessagesWidgetPublicData

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = MessagesWidgetPublicData
```

## Result family

[`messages.WidgetPublicData`](/reference/telegram/types/results/messages-widget-public-data/)

## Relationships

- Result family: [`messages.WidgetPublicData`](/reference/telegram/types/results/messages-widget-public-data/)
- Related constructors: [`messages.widgetPublicDataNotModified`](/reference/telegram/types/messages/widget-public-data-not-modified/)
- Returned by: [`messages.getWidgetPublicData`](/reference/telegram/functions/messages/get-widget-public-data/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
