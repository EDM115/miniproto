---
title: "inputAiComposeToneDefault"
description: "Telegram type inputAiComposeToneDefault returning InputAiComposeTone."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputAiComposeToneDefault"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x1fe9a9bf"
---

## Signature

```tl
inputAiComposeToneDefault#1fe9a9bf tone:string = InputAiComposeTone;
```

## Result type

`InputAiComposeTone`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| tone | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputAiComposeToneDefault
```

Public access: `miniproto.raw.types.InputAiComposeToneDefault`.

## Result family

[`InputAiComposeTone`](/reference/telegram/types/results/input-ai-compose-tone/)

## Relationships

- Result family: [`InputAiComposeTone`](/reference/telegram/types/results/input-ai-compose-tone/)
- Related constructors: [`inputAiComposeToneID`](/reference/telegram/types/base/input-ai-compose-tone-id/), [`inputAiComposeToneSingleUse`](/reference/telegram/types/base/input-ai-compose-tone-single-use/), [`inputAiComposeToneSlug`](/reference/telegram/types/base/input-ai-compose-tone-slug/)
- Accepted by: [`aicompose.deleteTone()`](/reference/telegram/functions/aicompose/delete-tone/), [`aicompose.getTone()`](/reference/telegram/functions/aicompose/get-tone/), [`aicompose.getToneExample()`](/reference/telegram/functions/aicompose/get-tone-example/), [`aicompose.saveTone()`](/reference/telegram/functions/aicompose/save-tone/), [`aicompose.updateTone()`](/reference/telegram/functions/aicompose/update-tone/), [`messages.composeMessageWithAI()`](/reference/telegram/functions/messages/compose-message-with-ai/), [`messages.composeRichMessageWithAI()`](/reference/telegram/functions/messages/compose-rich-message-with-ai/), [`inputAiComposeStyle`](/reference/telegram/types/base/input-ai-compose-style/)

[Schema sources](/reference/telegram/#provenance)
