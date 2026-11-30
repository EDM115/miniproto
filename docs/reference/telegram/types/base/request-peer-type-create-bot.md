---
title: "requestPeerTypeCreateBot"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "requestPeerTypeCreateBot"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x3e81e078"
---

# `requestPeerTypeCreateBot`

No description provided by the pinned schema.

## Signature

```tl
requestPeerTypeCreateBot#3e81e078 flags:# bot_managed:flags.0?true suggested_name:flags.1?string suggested_username:flags.2?string = RequestPeerType;
```

## Result type

`RequestPeerType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| bot_managed | flags.0?true | flags.0 | — | No description provided by the pinned schema. |
| suggested_name | flags.1?string | flags.1 | — | No description provided by the pinned schema. |
| suggested_username | flags.2?string | flags.2 | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| bot_managed | 0 | Controlled by `flags`; present when this bit is set. |
| suggested_name | 1 | Controlled by `flags`; present when this bit is set. |
| suggested_username | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import RequestPeerTypeCreateBot
```

Public access: `miniproto.raw.types.RequestPeerTypeCreateBot`.

## Class reference

```python
from miniproto.raw.types import RequestPeerTypeCreateBot

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = RequestPeerTypeCreateBot
```

## Result family

[`RequestPeerType`](/reference/telegram/types/results/request-peer-type/)

## Relationships

- Result family: [`RequestPeerType`](/reference/telegram/types/results/request-peer-type/)
- Related constructors: [`requestPeerTypeBroadcast`](/reference/telegram/types/base/request-peer-type-broadcast/), [`requestPeerTypeChat`](/reference/telegram/types/base/request-peer-type-chat/), [`requestPeerTypeUser`](/reference/telegram/types/base/request-peer-type-user/)
- Accepted by: [`buttonTypeRequestPeer`](/reference/telegram/types/base/button-type-request-peer/), [`inputButtonTypeRequestPeer`](/reference/telegram/types/base/input-button-type-request-peer/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
