---
title: "inputAiComposeStyle"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputAiComposeStyle"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0xa82101f0"
---

# `inputAiComposeStyle`

No description provided by the pinned schema.

## Signature

```tl
inputAiComposeStyle#a82101f0 flags:# emojify:flags.2?true proofread:flags.3?true tone:flags.0?InputAiComposeTone to_lang:flags.1?string = InputAiComposeStyle;
```

## Result type

`InputAiComposeStyle`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| emojify | flags.2?true | flags.2 | — | No description provided by the pinned schema. |
| proofread | flags.3?true | flags.3 | — | No description provided by the pinned schema. |
| tone | flags.0?InputAiComposeTone | flags.0 | — | No description provided by the pinned schema. |
| to_lang | flags.1?string | flags.1 | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| emojify | 2 | Controlled by `flags`; present when this bit is set. |
| proofread | 3 | Controlled by `flags`; present when this bit is set. |
| tone | 0 | Controlled by `flags`; present when this bit is set. |
| to_lang | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputAiComposeStyle
```

Public access: `miniproto.raw.types.InputAiComposeStyle`.

## Class reference

```python
from miniproto.raw.types import InputAiComposeStyle

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = InputAiComposeStyle
```

## Result family

[`InputAiComposeStyle`](/reference/telegram/types/results/input-ai-compose-style/)

## Relationships

- Result family: [`InputAiComposeStyle`](/reference/telegram/types/results/input-ai-compose-style/)
- Accepted by: [`aicompose.setChatStyle`](/reference/telegram/functions/aicompose/set-chat-style/), [`draftMessage`](/reference/telegram/types/base/draft-message/), [`draftMessageEmpty`](/reference/telegram/types/base/draft-message-empty/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
