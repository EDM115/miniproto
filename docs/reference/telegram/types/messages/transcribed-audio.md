---
title: "messages.transcribedAudio"
description: "Telegram type messages.transcribedAudio returning messages.TranscribedAudio."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.transcribedAudio"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xcfb9d957"
---

## Signature

```tl
messages.transcribedAudio#cfb9d957 flags:# pending:flags.0?true transcription_id:long text:string trial_remains_num:flags.1?int trial_remains_until_date:flags.1?int = messages.TranscribedAudio;
```

## Result type

`messages.TranscribedAudio`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| pending | flags.0?true | flags.0 | — |  |
| transcription_id | long | — | — |  |
| text | string | — | — |  |
| trial_remains_num | flags.1?int | flags.1 | — |  |
| trial_remains_until_date | flags.1?int | flags.1 | — |  |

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

## Result family

[`messages.TranscribedAudio`](/reference/telegram/types/results/messages-transcribed-audio/)

## Relationships

- Result family: [`messages.TranscribedAudio`](/reference/telegram/types/results/messages-transcribed-audio/)
- Returned by: [`messages.transcribeAudio()`](/reference/telegram/functions/messages/transcribe-audio/), [`messages.transcribeAudioFile()`](/reference/telegram/functions/messages/transcribe-audio-file/)

[Schema sources](/reference/telegram/#provenance)
