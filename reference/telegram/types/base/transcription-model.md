# transcriptionModel

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/transcription-model/

## Signature

```tl
transcriptionModel#00c16f15 document:Document languages:Vector<string> version:int = TranscriptionModel;
```

## Result type

`TranscriptionModel`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| document | Document | — | — |  |
| languages | Vector<string> | — | — |  |
| version | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import TranscriptionModel
```

Public access: `miniproto.raw.types.TranscriptionModel`.

## Result family

[`TranscriptionModel`](https://edm115.github.io/miniproto/reference/telegram/types/results/transcription-model.md)

## Relationships

- Result family: [`TranscriptionModel`](https://edm115.github.io/miniproto/reference/telegram/types/results/transcription-model.md)
- Returned by: [`messages.getTranscriptionModels()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-transcription-models.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
