---
title: "messages.composeRichMessageWithAI"
description: "Telegram function messages.composeRichMessageWithAI() returning messages.ComposedRichMessageWithAI."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.composeRichMessageWithAI"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x8d7ae6af"
---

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

[`messages.ComposedRichMessageWithAI`](/reference/telegram/types/results/messages-composed-rich-message-with-ai/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

[`InputAiComposeTone`](/reference/telegram/types/results/input-ai-compose-tone/), [`InputRichMessage`](/reference/telegram/types/results/input-rich-message/)
Known selected constructors: [`inputAiComposeToneDefault`](/reference/telegram/types/base/input-ai-compose-tone-default/), [`inputAiComposeToneID`](/reference/telegram/types/base/input-ai-compose-tone-id/), [`inputAiComposeToneSingleUse`](/reference/telegram/types/base/input-ai-compose-tone-single-use/), [`inputAiComposeToneSlug`](/reference/telegram/types/base/input-ai-compose-tone-slug/), [`inputRichMessage`](/reference/telegram/types/base/input-rich-message/), [`inputRichMessageHTML`](/reference/telegram/types/base/input-rich-message-html/), [`inputRichMessageMarkdown`](/reference/telegram/types/base/input-rich-message-markdown/)

## Returned types

[`messages.ComposedRichMessageWithAI`](/reference/telegram/types/results/messages-composed-rich-message-with-ai/)
Known selected constructors: [`messages.composedRichMessageWithAI`](/reference/telegram/types/messages/composed-rich-message-with-ai/)

## Related methods

[`aicompose.deleteTone()`](/reference/telegram/functions/aicompose/delete-tone/), [`aicompose.getTone()`](/reference/telegram/functions/aicompose/get-tone/), [`aicompose.getToneExample()`](/reference/telegram/functions/aicompose/get-tone-example/), [`aicompose.saveTone()`](/reference/telegram/functions/aicompose/save-tone/), [`aicompose.updateTone()`](/reference/telegram/functions/aicompose/update-tone/), [`ephemeral.editMessage()`](/reference/telegram/functions/ephemeral/edit-message/), [`ephemeral.sendMessage()`](/reference/telegram/functions/ephemeral/send-message/), [`messages.composeMessageWithAI()`](/reference/telegram/functions/messages/compose-message-with-ai/), [`messages.editInlineBotMessage()`](/reference/telegram/functions/messages/edit-inline-bot-message/), [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.saveDraft()`](/reference/telegram/functions/messages/save-draft/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.translateRichMessage()`](/reference/telegram/functions/messages/translate-rich-message/)

[Schema sources](/reference/telegram/#provenance)
