---
title: "messages.composedMessageWithAI"
description: "Telegram type messages.composedMessageWithAI returning messages.ComposedMessageWithAI."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.composedMessageWithAI"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x90d7adfa"
---

## Signature

```tl
messages.composedMessageWithAI#90d7adfa flags:# result_text:TextWithEntities diff_text:flags.0?TextWithEntities = messages.ComposedMessageWithAI;
```

## Result type

`messages.ComposedMessageWithAI`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| result_text | TextWithEntities | — | — |  |
| diff_text | flags.0?TextWithEntities | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| diff_text | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesComposedMessageWithAI
```

Public access: `miniproto.raw.types.MessagesComposedMessageWithAI`.

## Result family

[`messages.ComposedMessageWithAI`](/reference/telegram/types/results/messages-composed-message-with-ai/)

## Relationships

- Result family: [`messages.ComposedMessageWithAI`](/reference/telegram/types/results/messages-composed-message-with-ai/)
- Returned by: [`messages.composeMessageWithAI()`](/reference/telegram/functions/messages/compose-message-with-ai/)

[Schema sources](/reference/telegram/#provenance)
