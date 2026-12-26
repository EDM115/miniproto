---
title: "inputAiComposeToneSingleUse"
description: "Telegram type inputAiComposeToneSingleUse returning InputAiComposeTone."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputAiComposeToneSingleUse"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x0e0c35af"
---

## Signature

```tl
inputAiComposeToneSingleUse#0e0c35af custom_prompt:string = InputAiComposeTone;
```

## Result type

`InputAiComposeTone`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| custom_prompt | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputAiComposeToneSingleUse
```

Public access: `miniproto.raw.types.InputAiComposeToneSingleUse`.

## Result family

[`InputAiComposeTone`](/reference/telegram/types/results/input-ai-compose-tone/)

## Relationships

- Result family: [`InputAiComposeTone`](/reference/telegram/types/results/input-ai-compose-tone/)
- Related constructors: [`inputAiComposeToneDefault`](/reference/telegram/types/base/input-ai-compose-tone-default/), [`inputAiComposeToneID`](/reference/telegram/types/base/input-ai-compose-tone-id/), [`inputAiComposeToneSlug`](/reference/telegram/types/base/input-ai-compose-tone-slug/)
- Accepted by: [`aicompose.deleteTone()`](/reference/telegram/functions/aicompose/delete-tone/), [`aicompose.getTone()`](/reference/telegram/functions/aicompose/get-tone/), [`aicompose.getToneExample()`](/reference/telegram/functions/aicompose/get-tone-example/), [`aicompose.saveTone()`](/reference/telegram/functions/aicompose/save-tone/), [`aicompose.updateTone()`](/reference/telegram/functions/aicompose/update-tone/), [`messages.composeMessageWithAI()`](/reference/telegram/functions/messages/compose-message-with-ai/), [`messages.composeRichMessageWithAI()`](/reference/telegram/functions/messages/compose-rich-message-with-ai/), [`inputAiComposeStyle`](/reference/telegram/types/base/input-ai-compose-style/)

[Schema sources](/reference/telegram/#provenance)
