---
title: "langpack.getLanguage"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "langpack.getLanguage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "langpack"
schema_source: "tdlib"
constructor_id: "0x6a596502"
---

# `langpack.getLanguage`

No description provided by the pinned schema.

## Signature

```tl
langpack.getLanguage#6a596502 lang_pack:string lang_code:string = LangPackLanguage;
```

## Result type

`LangPackLanguage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| lang_pack | string | — | — | No description provided by the pinned schema. |
| lang_code | string | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.functions import LangpackGetLanguage
```

Public access: `miniproto.raw.functions.LangpackGetLanguage`.

## Class reference

```python
from miniproto.raw.functions import LangpackGetLanguage

# Refer to the raw request class without constructing it or calling Telegram
request_type = LangpackGetLanguage
```

## Result family

[`LangPackLanguage`](/reference/telegram/types/results/lang-pack-language/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`LANG_CODE_NOT_SUPPORTED`](/reference/telegram/errors/lang-code-not-supported/) | The specified language code is not supported. |
| 400 | [`LANG_PACK_INVALID`](/reference/telegram/errors/lang-pack-invalid/) | The provided language pack is invalid. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`LangPackLanguage`](/reference/telegram/types/results/lang-pack-language/)
Known selected constructors: [`langPackLanguage`](/reference/telegram/types/base/lang-pack-language/)

## Related methods

[`langpack.getLanguages`](/reference/telegram/functions/langpack/get-languages/)

## Availability evidence

- unauthenticated allowed
- user only

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
