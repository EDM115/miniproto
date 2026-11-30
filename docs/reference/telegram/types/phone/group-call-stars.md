---
title: "phone.groupCallStars"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "phone.groupCallStars"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "phone"
schema_source: "tdlib"
constructor_id: "0x9d1dbd26"
---

# `phone.groupCallStars`

No description provided by the pinned schema.

## Signature

```tl
phone.groupCallStars#9d1dbd26 total_stars:long top_donors:Vector<GroupCallDonor> chats:Vector<Chat> users:Vector<User> = phone.GroupCallStars;
```

## Result type

`phone.GroupCallStars`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| total_stars | long | — | — | No description provided by the pinned schema. |
| top_donors | Vector<GroupCallDonor> | — | — | No description provided by the pinned schema. |
| chats | Vector<Chat> | — | — | No description provided by the pinned schema. |
| users | Vector<User> | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import PhoneGroupCallStars
```

Public access: `miniproto.raw.types.PhoneGroupCallStars`.

## Class reference

```python
from miniproto.raw.types import PhoneGroupCallStars

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = PhoneGroupCallStars
```

## Result family

[`phone.GroupCallStars`](/reference/telegram/types/results/phone-group-call-stars/)

## Relationships

- Result family: [`phone.GroupCallStars`](/reference/telegram/types/results/phone-group-call-stars/)
- Returned by: [`phone.getGroupCallStars`](/reference/telegram/functions/phone/get-group-call-stars/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
