---
title: "aiComposeToneExample"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "aiComposeToneExample"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0xf1d628ec"
---

# `aiComposeToneExample`

No description provided by the pinned schema.

## Signature

```tl
aiComposeToneExample#f1d628ec from:TextWithEntities to:TextWithEntities = AiComposeToneExample;
```

## Result type

`AiComposeToneExample`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| from | TextWithEntities | — | — | No description provided by the pinned schema. |
| to | TextWithEntities | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import AiComposeToneExample
```

Public access: `miniproto.raw.types.AiComposeToneExample`.

## Class reference

```python
from miniproto.raw.types import AiComposeToneExample

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = AiComposeToneExample
```

## Result family

[`AiComposeToneExample`](/reference/telegram/types/results/ai-compose-tone-example/)

## Relationships

- Result family: [`AiComposeToneExample`](/reference/telegram/types/results/ai-compose-tone-example/)
- Accepted by: [`aiComposeTone`](/reference/telegram/types/base/ai-compose-tone/)
- Returned by: [`aicompose.getToneExample`](/reference/telegram/functions/aicompose/get-tone-example/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
