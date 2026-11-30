---
title: "draftMessageEmpty"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "draftMessageEmpty"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x22c44bc8"
---

# `draftMessageEmpty`

No description provided by the pinned schema.

## Signature

```tl
draftMessageEmpty#22c44bc8 flags:# date:flags.0?int ai_style:flags.1?InputAiComposeStyle = DraftMessage;
```

## Result type

`DraftMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| date | flags.0?int | flags.0 | — | No description provided by the pinned schema. |
| ai_style | flags.1?InputAiComposeStyle | flags.1 | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| date | 0 | Controlled by `flags`; present when this bit is set. |
| ai_style | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import DraftMessageEmpty
```

Public access: `miniproto.raw.types.DraftMessageEmpty`.

## Class reference

```python
from miniproto.raw.types import DraftMessageEmpty

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = DraftMessageEmpty
```

## Result family

[`DraftMessage`](/reference/telegram/types/results/draft-message/)

## Relationships

- Result family: [`DraftMessage`](/reference/telegram/types/results/draft-message/)
- Related constructors: [`draftMessage`](/reference/telegram/types/base/draft-message/)
- Accepted by: [`dialog`](/reference/telegram/types/base/dialog/), [`forumTopic`](/reference/telegram/types/base/forum-topic/), [`monoForumDialog`](/reference/telegram/types/base/mono-forum-dialog/), [`updateDraftMessage`](/reference/telegram/types/base/update-draft-message/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
