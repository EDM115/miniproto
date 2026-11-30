---
title: "recentMeUrlChatInvite"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "recentMeUrlChatInvite"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0xeb49081d"
---

# `recentMeUrlChatInvite`

No description provided by the pinned schema.

## Signature

```tl
recentMeUrlChatInvite#eb49081d url:string chat_invite:ChatInvite = RecentMeUrl;
```

## Result type

`RecentMeUrl`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| url | string | — | — | No description provided by the pinned schema. |
| chat_invite | ChatInvite | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import RecentMeUrlChatInvite
```

Public access: `miniproto.raw.types.RecentMeUrlChatInvite`.

## Class reference

```python
from miniproto.raw.types import RecentMeUrlChatInvite

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = RecentMeUrlChatInvite
```

## Result family

[`RecentMeUrl`](/reference/telegram/types/results/recent-me-url/)

## Relationships

- Result family: [`RecentMeUrl`](/reference/telegram/types/results/recent-me-url/)
- Related constructors: [`recentMeUrlChat`](/reference/telegram/types/base/recent-me-url-chat/), [`recentMeUrlStickerSet`](/reference/telegram/types/base/recent-me-url-sticker-set/), [`recentMeUrlUnknown`](/reference/telegram/types/base/recent-me-url-unknown/), [`recentMeUrlUser`](/reference/telegram/types/base/recent-me-url-user/)
- Accepted by: [`help.recentMeUrls`](/reference/telegram/types/help/recent-me-urls/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
