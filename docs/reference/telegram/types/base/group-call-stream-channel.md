---
title: "groupCallStreamChannel"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "groupCallStreamChannel"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x80eb48af"
---

# `groupCallStreamChannel`

No description provided by the pinned schema.

## Signature

```tl
groupCallStreamChannel#80eb48af channel:int scale:int last_timestamp_ms:long = GroupCallStreamChannel;
```

## Result type

`GroupCallStreamChannel`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| channel | int | — | — | No description provided by the pinned schema. |
| scale | int | — | — | No description provided by the pinned schema. |
| last_timestamp_ms | long | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import GroupCallStreamChannel
```

Public access: `miniproto.raw.types.GroupCallStreamChannel`.

## Class reference

```python
from miniproto.raw.types import GroupCallStreamChannel

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = GroupCallStreamChannel
```

## Result family

[`GroupCallStreamChannel`](/reference/telegram/types/results/group-call-stream-channel/)

## Relationships

- Result family: [`GroupCallStreamChannel`](/reference/telegram/types/results/group-call-stream-channel/)
- Accepted by: [`phone.groupCallStreamChannels`](/reference/telegram/types/phone/group-call-stream-channels/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
