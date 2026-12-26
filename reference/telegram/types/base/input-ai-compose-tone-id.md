# inputAiComposeToneID

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-ai-compose-tone-id/

## Signature

```tl
inputAiComposeToneID#0773c080 id:long access_hash:long = InputAiComposeTone;
```

## Result type

`InputAiComposeTone`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| access_hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputAiComposeToneID
```

Public access: `miniproto.raw.types.InputAiComposeToneID`.

## Result family

[`InputAiComposeTone`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-ai-compose-tone.md)

## Relationships

- Result family: [`InputAiComposeTone`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-ai-compose-tone.md)
- Related constructors: [`inputAiComposeToneDefault`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-ai-compose-tone-default.md), [`inputAiComposeToneSingleUse`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-ai-compose-tone-single-use.md), [`inputAiComposeToneSlug`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-ai-compose-tone-slug.md)
- Accepted by: [`aicompose.deleteTone()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/delete-tone.md), [`aicompose.getTone()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/get-tone.md), [`aicompose.getToneExample()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/get-tone-example.md), [`aicompose.saveTone()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/save-tone.md), [`aicompose.updateTone()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/update-tone.md), [`messages.composeMessageWithAI()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/compose-message-with-ai.md), [`messages.composeRichMessageWithAI()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/compose-rich-message-with-ai.md), [`inputAiComposeStyle`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-ai-compose-style.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
