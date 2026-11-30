---
title: "groupCallDonor"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "groupCallDonor"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0xee430c85"
---

# `groupCallDonor`

No description provided by the pinned schema.

## Signature

```tl
groupCallDonor#ee430c85 flags:# top:flags.0?true my:flags.1?true peer_id:flags.3?Peer stars:long = GroupCallDonor;
```

## Result type

`GroupCallDonor`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| top | flags.0?true | flags.0 | — | No description provided by the pinned schema. |
| my | flags.1?true | flags.1 | — | No description provided by the pinned schema. |
| peer_id | flags.3?Peer | flags.3 | — | No description provided by the pinned schema. |
| stars | long | — | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| top | 0 | Controlled by `flags`; present when this bit is set. |
| my | 1 | Controlled by `flags`; present when this bit is set. |
| peer_id | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import GroupCallDonor
```

Public access: `miniproto.raw.types.GroupCallDonor`.

## Class reference

```python
from miniproto.raw.types import GroupCallDonor

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = GroupCallDonor
```

## Result family

[`GroupCallDonor`](/reference/telegram/types/results/group-call-donor/)

## Relationships

- Result family: [`GroupCallDonor`](/reference/telegram/types/results/group-call-donor/)
- Accepted by: [`phone.groupCallStars`](/reference/telegram/types/phone/group-call-stars/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
