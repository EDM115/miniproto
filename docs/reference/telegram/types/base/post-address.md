---
title: "postAddress"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "postAddress"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x1e8caaeb"
---

# `postAddress`

No description provided by the pinned schema.

## Signature

```tl
postAddress#1e8caaeb street_line1:string street_line2:string city:string state:string country_iso2:string post_code:string = PostAddress;
```

## Result type

`PostAddress`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| street_line1 | string | — | — | No description provided by the pinned schema. |
| street_line2 | string | — | — | No description provided by the pinned schema. |
| city | string | — | — | No description provided by the pinned schema. |
| state | string | — | — | No description provided by the pinned schema. |
| country_iso2 | string | — | — | No description provided by the pinned schema. |
| post_code | string | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import PostAddress
```

Public access: `miniproto.raw.types.PostAddress`.

## Class reference

```python
from miniproto.raw.types import PostAddress

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = PostAddress
```

## Result family

[`PostAddress`](/reference/telegram/types/results/post-address/)

## Relationships

- Result family: [`PostAddress`](/reference/telegram/types/results/post-address/)
- Accepted by: [`paymentRequestedInfo`](/reference/telegram/types/base/payment-requested-info/), [`updateBotShippingQuery`](/reference/telegram/types/base/update-bot-shipping-query/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
