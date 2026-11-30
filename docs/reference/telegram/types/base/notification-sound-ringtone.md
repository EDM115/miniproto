---
title: "notificationSoundRingtone"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "notificationSoundRingtone"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0xff6c8049"
---

# `notificationSoundRingtone`

No description provided by the pinned schema.

## Signature

```tl
notificationSoundRingtone#ff6c8049 id:long = NotificationSound;
```

## Result type

`NotificationSound`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import NotificationSoundRingtone
```

Public access: `miniproto.raw.types.NotificationSoundRingtone`.

## Class reference

```python
from miniproto.raw.types import NotificationSoundRingtone

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = NotificationSoundRingtone
```

## Result family

[`NotificationSound`](/reference/telegram/types/results/notification-sound/)

## Relationships

- Result family: [`NotificationSound`](/reference/telegram/types/results/notification-sound/)
- Related constructors: [`notificationSoundDefault`](/reference/telegram/types/base/notification-sound-default/), [`notificationSoundLocal`](/reference/telegram/types/base/notification-sound-local/), [`notificationSoundNone`](/reference/telegram/types/base/notification-sound-none/)
- Accepted by: [`inputPeerNotifySettings`](/reference/telegram/types/base/input-peer-notify-settings/), [`peerNotifySettings`](/reference/telegram/types/base/peer-notify-settings/), [`reactionsNotifySettings`](/reference/telegram/types/base/reactions-notify-settings/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
