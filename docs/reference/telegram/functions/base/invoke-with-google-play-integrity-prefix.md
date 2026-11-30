---
title: "invokeWithGooglePlayIntegrityPrefix"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "invokeWithGooglePlayIntegrityPrefix"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x1df92984"
---

# `invokeWithGooglePlayIntegrityPrefix`

No description provided by the pinned schema.

## Signature

```tl
invokeWithGooglePlayIntegrityPrefix#1df92984 nonce:string token:string = Error;
```

## Result type

`Error`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| nonce | string | — | — | No description provided by the pinned schema. |
| token | string | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.functions import InvokeWithGooglePlayIntegrityPrefix
```

Public access: `miniproto.raw.functions.InvokeWithGooglePlayIntegrityPrefix`.

## Class reference

```python
from miniproto.raw.functions import InvokeWithGooglePlayIntegrityPrefix

# Refer to the raw request class without constructing it or calling Telegram
request_type = InvokeWithGooglePlayIntegrityPrefix
```

## Result family

[`Error`](/reference/telegram/types/results/error/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`Error`](/reference/telegram/types/results/error/)
Known selected constructors: [`error`](/reference/telegram/types/base/error/)

## Related methods

[`invokeWithApnsSecretPrefix`](/reference/telegram/functions/base/invoke-with-apns-secret-prefix/), [`invokeWithBusinessConnectionPrefix`](/reference/telegram/functions/base/invoke-with-business-connection-prefix/), [`invokeWithReCaptchaPrefix`](/reference/telegram/functions/base/invoke-with-re-captcha-prefix/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
