---
title: "messages.getTranscriptionModels"
description: "Telegram function messages.getTranscriptionModels() returning Vector<TranscriptionModel>."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getTranscriptionModels"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x081f6321"
---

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

[`TranscriptionModel`](/reference/telegram/types/results/transcription-model/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`TranscriptionModel`](/reference/telegram/types/results/transcription-model/)
Known selected constructors: [`transcriptionModel`](/reference/telegram/types/base/transcription-model/)

[Schema sources](/reference/telegram/#provenance)
