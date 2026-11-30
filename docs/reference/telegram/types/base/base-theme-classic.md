---
title: "baseThemeClassic"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "baseThemeClassic"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0xc3a12462"
---

# `baseThemeClassic`

No description provided by the pinned schema.

## Signature

```tl
baseThemeClassic#c3a12462 = BaseTheme;
```

## Result type

`BaseTheme`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import BaseThemeClassic
```

Public access: `miniproto.raw.types.BaseThemeClassic`.

## Class reference

```python
from miniproto.raw.types import BaseThemeClassic

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = BaseThemeClassic
```

## Result family

[`BaseTheme`](/reference/telegram/types/results/base-theme/)

## Relationships

- Result family: [`BaseTheme`](/reference/telegram/types/results/base-theme/)
- Related constructors: [`baseThemeArctic`](/reference/telegram/types/base/base-theme-arctic/), [`baseThemeDay`](/reference/telegram/types/base/base-theme-day/), [`baseThemeNight`](/reference/telegram/types/base/base-theme-night/), [`baseThemeTinted`](/reference/telegram/types/base/base-theme-tinted/)
- Accepted by: [`account.installTheme`](/reference/telegram/functions/account/install-theme/), [`inputThemeSettings`](/reference/telegram/types/base/input-theme-settings/), [`themeSettings`](/reference/telegram/types/base/theme-settings/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
