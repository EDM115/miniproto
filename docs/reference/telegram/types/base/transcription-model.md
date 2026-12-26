---
title: "transcriptionModel"
description: "Telegram type transcriptionModel returning TranscriptionModel."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "transcriptionModel"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x00c16f15"
---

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

[`TranscriptionModel`](/reference/telegram/types/results/transcription-model/)

## Relationships

- Result family: [`TranscriptionModel`](/reference/telegram/types/results/transcription-model/)
- Returned by: [`messages.getTranscriptionModels()`](/reference/telegram/functions/messages/get-transcription-models/)

[Schema sources](/reference/telegram/#provenance)
