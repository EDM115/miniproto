# messages.getTranscriptionModels()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-transcription-models/

## Signature

```tl
messages.getTranscriptionModels#081f6321 version:int = Vector<TranscriptionModel>;
```

## Result type

`Vector<TranscriptionModel>`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| version | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetTranscriptionModels
```

Public access: `miniproto.raw.functions.MessagesGetTranscriptionModels`.

## Result family

[`TranscriptionModel`](https://edm115.github.io/miniproto/reference/telegram/types/results/transcription-model.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`TranscriptionModel`](https://edm115.github.io/miniproto/reference/telegram/types/results/transcription-model.md)
Known selected constructors: [`transcriptionModel`](https://edm115.github.io/miniproto/reference/telegram/types/base/transcription-model.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
