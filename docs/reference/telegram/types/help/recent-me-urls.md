---
title: "help.recentMeUrls"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "help.recentMeUrls"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
schema_source: "tdlib"
constructor_id: "0x0e0310d7"
---

# `help.recentMeUrls`

No description provided by the pinned schema.

## Signature

```tl
help.recentMeUrls#0e0310d7 urls:Vector<RecentMeUrl> chats:Vector<Chat> users:Vector<User> = help.RecentMeUrls;
```

## Result type

`help.RecentMeUrls`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| urls | Vector<RecentMeUrl> | — | — | No description provided by the pinned schema. |
| chats | Vector<Chat> | — | — | No description provided by the pinned schema. |
| users | Vector<User> | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import HelpRecentMeUrls
```

Public access: `miniproto.raw.types.HelpRecentMeUrls`.

## Class reference

```python
from miniproto.raw.types import HelpRecentMeUrls

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = HelpRecentMeUrls
```

## Result family

[`help.RecentMeUrls`](/reference/telegram/types/results/help-recent-me-urls/)

## Relationships

- Result family: [`help.RecentMeUrls`](/reference/telegram/types/results/help-recent-me-urls/)
- Returned by: [`help.getRecentMeUrls`](/reference/telegram/functions/help/get-recent-me-urls/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
