---
title: "inputAppEvent"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputAppEvent"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x1d1b1245"
---

# `inputAppEvent`

No description provided by the pinned schema.

## Signature

```tl
inputAppEvent#1d1b1245 time:double type:string peer:long data:JSONValue = InputAppEvent;
```

## Result type

`InputAppEvent`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| time | double | — | — | No description provided by the pinned schema. |
| type | string | — | — | No description provided by the pinned schema. |
| peer | long | — | — | No description provided by the pinned schema. |
| data | JSONValue | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import InputAppEvent
```

Public access: `miniproto.raw.types.InputAppEvent`.

## Class reference

```python
from miniproto.raw.types import InputAppEvent

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = InputAppEvent
```

## Result family

[`InputAppEvent`](/reference/telegram/types/results/input-app-event/)

## Relationships

- Result family: [`InputAppEvent`](/reference/telegram/types/results/input-app-event/)
- Accepted by: [`help.saveAppLog`](/reference/telegram/functions/help/save-app-log/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
