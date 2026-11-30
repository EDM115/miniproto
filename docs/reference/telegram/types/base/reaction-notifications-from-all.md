---
title: "reactionNotificationsFromAll"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "reactionNotificationsFromAll"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x4b9e22a0"
---

# `reactionNotificationsFromAll`

No description provided by the pinned schema.

## Signature

```tl
reactionNotificationsFromAll#4b9e22a0 = ReactionNotificationsFrom;
```

## Result type

`ReactionNotificationsFrom`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import ReactionNotificationsFromAll
```

Public access: `miniproto.raw.types.ReactionNotificationsFromAll`.

## Class reference

```python
from miniproto.raw.types import ReactionNotificationsFromAll

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = ReactionNotificationsFromAll
```

## Result family

[`ReactionNotificationsFrom`](/reference/telegram/types/results/reaction-notifications-from/)

## Relationships

- Result family: [`ReactionNotificationsFrom`](/reference/telegram/types/results/reaction-notifications-from/)
- Related constructors: [`reactionNotificationsFromContacts`](/reference/telegram/types/base/reaction-notifications-from-contacts/)
- Accepted by: [`reactionsNotifySettings`](/reference/telegram/types/base/reactions-notify-settings/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
