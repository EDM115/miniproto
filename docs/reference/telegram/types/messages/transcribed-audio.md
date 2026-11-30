---
title: "messages.transcribedAudio"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.transcribedAudio"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
schema_source: "tdlib"
constructor_id: "0xcfb9d957"
---

# `messages.transcribedAudio`

No description provided by the pinned schema.

## Signature

```tl
messages.transcribedAudio#cfb9d957 flags:# pending:flags.0?true transcription_id:long text:string trial_remains_num:flags.1?int trial_remains_until_date:flags.1?int = messages.TranscribedAudio;
```

## Result type

`messages.TranscribedAudio`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| pending | flags.0?true | flags.0 | — | No description provided by the pinned schema. |
| transcription_id | long | — | — | No description provided by the pinned schema. |
| text | string | — | — | No description provided by the pinned schema. |
| trial_remains_num | flags.1?int | flags.1 | — | No description provided by the pinned schema. |
| trial_remains_until_date | flags.1?int | flags.1 | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| pending | 0 | Controlled by `flags`; present when this bit is set. |
| trial_remains_num | 1 | Controlled by `flags`; present when this bit is set. |
| trial_remains_until_date | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesTranscribedAudio
```

Public access: `miniproto.raw.types.MessagesTranscribedAudio`.

## Class reference

```python
from miniproto.raw.types import MessagesTranscribedAudio

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = MessagesTranscribedAudio
```

## Result family

[`messages.TranscribedAudio`](/reference/telegram/types/results/messages-transcribed-audio/)

## Relationships

- Result family: [`messages.TranscribedAudio`](/reference/telegram/types/results/messages-transcribed-audio/)
- Returned by: [`messages.transcribeAudio`](/reference/telegram/functions/messages/transcribe-audio/), [`messages.transcribeAudioFile`](/reference/telegram/functions/messages/transcribe-audio-file/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
