---
title: "messageRange"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messageRange"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x0ae30253"
---

# `messageRange`

No description provided by the pinned schema.

## Signature

```tl
messageRange#0ae30253 min_id:int max_id:int = MessageRange;
```

## Result type

`MessageRange`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| min_id | int | — | — | No description provided by the pinned schema. |
| max_id | int | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import MessageRange
```

Public access: `miniproto.raw.types.MessageRange`.

## Class reference

```python
from miniproto.raw.types import MessageRange

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = MessageRange
```

## Result family

[`MessageRange`](/reference/telegram/types/results/message-range/)

## Relationships

- Result family: [`MessageRange`](/reference/telegram/types/results/message-range/)
- Accepted by: [`invokeWithMessagesRange`](/reference/telegram/functions/base/invoke-with-messages-range/), [`channelMessagesFilter`](/reference/telegram/types/base/channel-messages-filter/)
- Returned by: [`messages.getSplitRanges`](/reference/telegram/functions/messages/get-split-ranges/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
