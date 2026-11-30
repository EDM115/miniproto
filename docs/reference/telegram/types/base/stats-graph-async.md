---
title: "statsGraphAsync"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "statsGraphAsync"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x4a27eb2d"
---

# `statsGraphAsync`

No description provided by the pinned schema.

## Signature

```tl
statsGraphAsync#4a27eb2d token:string = StatsGraph;
```

## Result type

`StatsGraph`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| token | string | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import StatsGraphAsync
```

Public access: `miniproto.raw.types.StatsGraphAsync`.

## Class reference

```python
from miniproto.raw.types import StatsGraphAsync

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = StatsGraphAsync
```

## Result family

[`StatsGraph`](/reference/telegram/types/results/stats-graph/)

## Relationships

- Result family: [`StatsGraph`](/reference/telegram/types/results/stats-graph/)
- Related constructors: [`statsGraph`](/reference/telegram/types/base/stats-graph/), [`statsGraphError`](/reference/telegram/types/base/stats-graph-error/)
- Accepted by: [`payments.starsRevenueStats`](/reference/telegram/types/payments/stars-revenue-stats/), [`stats.broadcastStats`](/reference/telegram/types/stats/broadcast-stats/), [`stats.megagroupStats`](/reference/telegram/types/stats/megagroup-stats/), [`stats.messageStats`](/reference/telegram/types/stats/message-stats/), [`stats.pollStats`](/reference/telegram/types/stats/poll-stats/), [`stats.storyStats`](/reference/telegram/types/stats/story-stats/)
- Returned by: [`stats.loadAsyncGraph`](/reference/telegram/functions/stats/load-async-graph/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
