---
title: "messages.getVoipModels"
description: "Telegram function messages.getVoipModels() returning Vector<VoipModel>."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getVoipModels"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x208de40b"
---

## Signature

```tl
messages.getVoipModels#208de40b version:int = Vector<VoipModel>;
```

## Result type

`Vector<VoipModel>`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| version | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetVoipModels
```

Public access: `miniproto.raw.functions.MessagesGetVoipModels`.

## Result family

[`VoipModel`](/reference/telegram/types/results/voip-model/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`VoipModel`](/reference/telegram/types/results/voip-model/)
Known selected constructors: [`voipModel`](/reference/telegram/types/base/voip-model/)

[Schema sources](/reference/telegram/#provenance)
