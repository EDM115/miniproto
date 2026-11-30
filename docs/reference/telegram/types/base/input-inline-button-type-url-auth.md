---
title: "inputInlineButtonTypeUrlAuth"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputInlineButtonTypeUrlAuth"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x9961bcb4"
---

# `inputInlineButtonTypeUrlAuth`

No description provided by the pinned schema.

## Signature

```tl
inputInlineButtonTypeUrlAuth#9961bcb4 flags:# request_write_access:flags.0?true fwd_text:flags.1?string url:string bot:flags.2?InputUser = InlineButtonType;
```

## Result type

`InlineButtonType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| request_write_access | flags.0?true | flags.0 | — | No description provided by the pinned schema. |
| fwd_text | flags.1?string | flags.1 | — | No description provided by the pinned schema. |
| url | string | — | — | No description provided by the pinned schema. |
| bot | flags.2?InputUser | flags.2 | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| request_write_access | 0 | Controlled by `flags`; present when this bit is set. |
| fwd_text | 1 | Controlled by `flags`; present when this bit is set. |
| bot | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputInlineButtonTypeUrlAuth
```

Public access: `miniproto.raw.types.InputInlineButtonTypeUrlAuth`.

## Class reference

```python
from miniproto.raw.types import InputInlineButtonTypeUrlAuth

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = InputInlineButtonTypeUrlAuth
```

## Result family

[`InlineButtonType`](/reference/telegram/types/results/inline-button-type/)

## Relationships

- Result family: [`InlineButtonType`](/reference/telegram/types/results/inline-button-type/)
- Related constructors: [`inlineButtonTypeBuy`](/reference/telegram/types/base/inline-button-type-buy/), [`inlineButtonTypeCallback`](/reference/telegram/types/base/inline-button-type-callback/), [`inlineButtonTypeCopy`](/reference/telegram/types/base/inline-button-type-copy/), [`inlineButtonTypeDisabled`](/reference/telegram/types/base/inline-button-type-disabled/), [`inlineButtonTypeGame`](/reference/telegram/types/base/inline-button-type-game/), [`inlineButtonTypeSwitchInline`](/reference/telegram/types/base/inline-button-type-switch-inline/), [`inlineButtonTypeUrl`](/reference/telegram/types/base/inline-button-type-url/), [`inlineButtonTypeUrlAuth`](/reference/telegram/types/base/inline-button-type-url-auth/), [`inlineButtonTypeUserProfile`](/reference/telegram/types/base/inline-button-type-user-profile/), [`inlineButtonTypeWebView`](/reference/telegram/types/base/inline-button-type-web-view/), [`inputInlineButtonTypeUserProfile`](/reference/telegram/types/base/input-inline-button-type-user-profile/)
- Accepted by: [`keyboardInlineButton`](/reference/telegram/types/base/keyboard-inline-button/), [`pageButton`](/reference/telegram/types/base/page-button/), [`textButton`](/reference/telegram/types/base/text-button/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
