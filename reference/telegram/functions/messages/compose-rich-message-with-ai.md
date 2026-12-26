# messages.composeRichMessageWithAI()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/compose-rich-message-with-ai/

## Signature

```tl
messages.composeRichMessageWithAI#8d7ae6af flags:# proofread:flags.0?true emojify:flags.3?true text:flags.4?InputRichMessage translate_to_lang:flags.1?string tone:flags.2?InputAiComposeTone = messages.ComposedRichMessageWithAI;
```

## Result type

`messages.ComposedRichMessageWithAI`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| proofread | flags.0?true | flags.0 | — |  |
| emojify | flags.3?true | flags.3 | — |  |
| text | flags.4?InputRichMessage | flags.4 | — |  |
| translate_to_lang | flags.1?string | flags.1 | — |  |
| tone | flags.2?InputAiComposeTone | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| proofread | 0 | Controlled by `flags`; present when this bit is set. |
| emojify | 3 | Controlled by `flags`; present when this bit is set. |
| text | 4 | Controlled by `flags`; present when this bit is set. |
| translate_to_lang | 1 | Controlled by `flags`; present when this bit is set. |
| tone | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import MessagesComposeRichMessageWithAI
```

Public access: `miniproto.raw.functions.MessagesComposeRichMessageWithAI`.

## Result family

[`messages.ComposedRichMessageWithAI`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-composed-rich-message-with-ai.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

[`InputAiComposeTone`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-ai-compose-tone.md), [`InputRichMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-rich-message.md)
Known selected constructors: [`inputAiComposeToneDefault`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-ai-compose-tone-default.md), [`inputAiComposeToneID`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-ai-compose-tone-id.md), [`inputAiComposeToneSingleUse`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-ai-compose-tone-single-use.md), [`inputAiComposeToneSlug`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-ai-compose-tone-slug.md), [`inputRichMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-rich-message.md), [`inputRichMessageHTML`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-rich-message-html.md), [`inputRichMessageMarkdown`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-rich-message-markdown.md)

## Returned types

[`messages.ComposedRichMessageWithAI`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-composed-rich-message-with-ai.md)
Known selected constructors: [`messages.composedRichMessageWithAI`](https://edm115.github.io/miniproto/reference/telegram/types/messages/composed-rich-message-with-ai.md)

## Related methods

[`aicompose.deleteTone()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/delete-tone.md), [`aicompose.getTone()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/get-tone.md), [`aicompose.getToneExample()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/get-tone-example.md), [`aicompose.saveTone()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/save-tone.md), [`aicompose.updateTone()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/update-tone.md), [`ephemeral.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/ephemeral/edit-message.md), [`ephemeral.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/ephemeral/send-message.md), [`messages.composeMessageWithAI()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/compose-message-with-ai.md), [`messages.editInlineBotMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-inline-bot-message.md), [`messages.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-message.md), [`messages.saveDraft()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-draft.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`messages.translateRichMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/translate-rich-message.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
