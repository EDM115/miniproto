---
title: "langPackDifference"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "langPackDifference"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0xf385c1f6"
---

# `langPackDifference`

No description provided by the pinned schema.

## Signature

```tl
langPackDifference#f385c1f6 lang_code:string from_version:int version:int strings:Vector<LangPackString> = LangPackDifference;
```

## Result type

`LangPackDifference`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| lang_code | string | — | — | No description provided by the pinned schema. |
| from_version | int | — | — | No description provided by the pinned schema. |
| version | int | — | — | No description provided by the pinned schema. |
| strings | Vector<LangPackString> | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import LangPackDifference
```

Public access: `miniproto.raw.types.LangPackDifference`.

## Class reference

```python
from miniproto.raw.types import LangPackDifference

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = LangPackDifference
```

## Result family

[`LangPackDifference`](/reference/telegram/types/results/lang-pack-difference/)

## Relationships

- Result family: [`LangPackDifference`](/reference/telegram/types/results/lang-pack-difference/)
- Accepted by: [`updateLangPack`](/reference/telegram/types/base/update-lang-pack/)
- Returned by: [`langpack.getDifference`](/reference/telegram/functions/langpack/get-difference/), [`langpack.getLangPack`](/reference/telegram/functions/langpack/get-lang-pack/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
