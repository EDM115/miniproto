---
title: "phone.groupCall"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "phone.groupCall"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "phone"
schema_source: "tdlib"
constructor_id: "0x9e727aad"
---

# `phone.groupCall`

No description provided by the pinned schema.

## Signature

```tl
phone.groupCall#9e727aad call:GroupCall participants:Vector<GroupCallParticipant> participants_next_offset:string chats:Vector<Chat> users:Vector<User> = phone.GroupCall;
```

## Result type

`phone.GroupCall`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| call | GroupCall | — | — | No description provided by the pinned schema. |
| participants | Vector<GroupCallParticipant> | — | — | No description provided by the pinned schema. |
| participants_next_offset | string | — | — | No description provided by the pinned schema. |
| chats | Vector<Chat> | — | — | No description provided by the pinned schema. |
| users | Vector<User> | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import PhoneGroupCall
```

Public access: `miniproto.raw.types.PhoneGroupCall`.

## Class reference

```python
from miniproto.raw.types import PhoneGroupCall

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = PhoneGroupCall
```

## Result family

[`phone.GroupCall`](/reference/telegram/types/results/phone-group-call/)

## Relationships

- Result family: [`phone.GroupCall`](/reference/telegram/types/results/phone-group-call/)
- Returned by: [`phone.getGroupCall`](/reference/telegram/functions/phone/get-group-call/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
