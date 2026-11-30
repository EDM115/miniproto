---
title: "urlAuthResultDefault"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "urlAuthResultDefault"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0xa9d6db1f"
---

# `urlAuthResultDefault`

No description provided by the pinned schema.

## Signature

```tl
urlAuthResultDefault#a9d6db1f = UrlAuthResult;
```

## Result type

`UrlAuthResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import UrlAuthResultDefault
```

Public access: `miniproto.raw.types.UrlAuthResultDefault`.

## Class reference

```python
from miniproto.raw.types import UrlAuthResultDefault

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = UrlAuthResultDefault
```

## Result family

[`UrlAuthResult`](/reference/telegram/types/results/url-auth-result/)

## Relationships

- Result family: [`UrlAuthResult`](/reference/telegram/types/results/url-auth-result/)
- Related constructors: [`urlAuthResultAccepted`](/reference/telegram/types/base/url-auth-result-accepted/), [`urlAuthResultRequest`](/reference/telegram/types/base/url-auth-result-request/)
- Returned by: [`messages.acceptUrlAuth`](/reference/telegram/functions/messages/accept-url-auth/), [`messages.requestUrlAuth`](/reference/telegram/functions/messages/request-url-auth/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
