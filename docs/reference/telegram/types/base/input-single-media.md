---
title: "inputSingleMedia"
description: "Telegram type inputSingleMedia returning InputSingleMedia."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputSingleMedia"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x1cc6e91f"
---

## Signature

```tl
inputSingleMedia#1cc6e91f flags:# media:InputMedia random_id:long message:string entities:flags.0?Vector<MessageEntity> = InputSingleMedia;
```

## Result type

`InputSingleMedia`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| media | InputMedia | — | — |  |
| random_id | long | — | — |  |
| message | string | — | — |  |
| entities | flags.0?Vector<MessageEntity> | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| entities | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputSingleMedia
```

Public access: `miniproto.raw.types.InputSingleMedia`.

## Result family

[`InputSingleMedia`](/reference/telegram/types/results/input-single-media/)

## Relationships

- Result family: [`InputSingleMedia`](/reference/telegram/types/results/input-single-media/)
- Accepted by: [`messages.sendMultiMedia()`](/reference/telegram/functions/messages/send-multi-media/)

[Schema sources](/reference/telegram/#provenance)
