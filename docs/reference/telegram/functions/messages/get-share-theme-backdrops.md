---
title: "messages.getShareThemeBackdrops"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getShareThemeBackdrops"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
schema_source: "tdlib"
constructor_id: "0xf4599ef2"
---

# `messages.getShareThemeBackdrops`

No description provided by the pinned schema.

## Signature

```tl
messages.getShareThemeBackdrops#f4599ef2 hash:int = ShareThemeBackdrops;
```

## Result type

`ShareThemeBackdrops`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.functions import MessagesGetShareThemeBackdrops
```

Public access: `miniproto.raw.functions.MessagesGetShareThemeBackdrops`.

## Class reference

```python
from miniproto.raw.functions import MessagesGetShareThemeBackdrops

# Refer to the raw request class without constructing it or calling Telegram
request_type = MessagesGetShareThemeBackdrops
```

## Result family

[`ShareThemeBackdrops`](/reference/telegram/types/results/share-theme-backdrops/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`ShareThemeBackdrops`](/reference/telegram/types/results/share-theme-backdrops/)
Known selected constructors: [`shareThemeBackdrops`](/reference/telegram/types/base/share-theme-backdrops/), [`shareThemeBackdropsNotModified`](/reference/telegram/types/base/share-theme-backdrops-not-modified/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
