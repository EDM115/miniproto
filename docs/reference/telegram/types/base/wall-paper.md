---
title: "wallPaper"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "wallPaper"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0xa437c3ed"
---

# `wallPaper`

No description provided by the pinned schema.

## Signature

```tl
wallPaper#a437c3ed id:long flags:# creator:flags.0?true default:flags.1?true pattern:flags.3?true dark:flags.4?true access_hash:long slug:string document:Document settings:flags.2?WallPaperSettings = WallPaper;
```

## Result type

`WallPaper`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — | No description provided by the pinned schema. |
| flags | # | flag word | — | No description provided by the pinned schema. |
| creator | flags.0?true | flags.0 | — | No description provided by the pinned schema. |
| default | flags.1?true | flags.1 | — | No description provided by the pinned schema. |
| pattern | flags.3?true | flags.3 | — | No description provided by the pinned schema. |
| dark | flags.4?true | flags.4 | — | No description provided by the pinned schema. |
| access_hash | long | — | — | No description provided by the pinned schema. |
| slug | string | — | — | No description provided by the pinned schema. |
| document | Document | — | — | No description provided by the pinned schema. |
| settings | flags.2?WallPaperSettings | flags.2 | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| creator | 0 | Controlled by `flags`; present when this bit is set. |
| default | 1 | Controlled by `flags`; present when this bit is set. |
| pattern | 3 | Controlled by `flags`; present when this bit is set. |
| dark | 4 | Controlled by `flags`; present when this bit is set. |
| settings | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WallPaper
```

Public access: `miniproto.raw.types.WallPaper`.

## Class reference

```python
from miniproto.raw.types import WallPaper

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = WallPaper
```

## Result family

[`WallPaper`](/reference/telegram/types/results/wall-paper/)

## Relationships

- Result family: [`WallPaper`](/reference/telegram/types/results/wall-paper/)
- Related constructors: [`wallPaperNoFile`](/reference/telegram/types/base/wall-paper-no-file/)
- Accepted by: [`account.wallPapers`](/reference/telegram/types/account/wall-papers/), [`channelAdminLogEventActionChangeWallpaper`](/reference/telegram/types/base/channel-admin-log-event-action-change-wallpaper/), [`channelFull`](/reference/telegram/types/base/channel-full/), [`messageActionSetChatWallPaper`](/reference/telegram/types/base/message-action-set-chat-wall-paper/), [`themeSettings`](/reference/telegram/types/base/theme-settings/), [`updatePeerWallpaper`](/reference/telegram/types/base/update-peer-wallpaper/), [`userFull`](/reference/telegram/types/base/user-full/)
- Returned by: [`account.getMultiWallPapers`](/reference/telegram/functions/account/get-multi-wall-papers/), [`account.getWallPaper`](/reference/telegram/functions/account/get-wall-paper/), [`account.uploadWallPaper`](/reference/telegram/functions/account/upload-wall-paper/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
