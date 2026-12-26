# messages.transcribedAudio

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/transcribed-audio/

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

[`messages.TranscribedAudio`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-transcribed-audio.md)

## Relationships

- Result family: [`messages.TranscribedAudio`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-transcribed-audio.md)
- Returned by: [`messages.transcribeAudio()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/transcribe-audio.md), [`messages.transcribeAudioFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/transcribe-audio-file.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
