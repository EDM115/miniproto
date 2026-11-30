---
title: "recentStory"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "recentStory"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x711d692d"
---

# `recentStory`

No description provided by the pinned schema.

## Signature

```tl
recentStory#711d692d flags:# live:flags.0?true max_id:flags.1?int = RecentStory;
```

## Result type

`RecentStory`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| live | flags.0?true | flags.0 | — | No description provided by the pinned schema. |
| max_id | flags.1?int | flags.1 | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| live | 0 | Controlled by `flags`; present when this bit is set. |
| max_id | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import RecentStory
```

Public access: `miniproto.raw.types.RecentStory`.

## Class reference

```python
from miniproto.raw.types import RecentStory

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = RecentStory
```

## Result family

[`RecentStory`](/reference/telegram/types/results/recent-story/)

## Relationships

- Result family: [`RecentStory`](/reference/telegram/types/results/recent-story/)
- Accepted by: [`channel`](/reference/telegram/types/base/channel/), [`user`](/reference/telegram/types/base/user/)
- Returned by: [`stories.getPeerMaxIDs`](/reference/telegram/functions/stories/get-peer-max-ids/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
