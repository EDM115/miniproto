# inputRichMessageMarkdown

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-rich-message-markdown/

## Signature

```tl
inputRichMessageMarkdown#004b572c flags:# rtl:flags.0?true noautolink:flags.1?true markdown:string files:flags.2?Vector<InputRichFile> = InputRichMessage;
```

## Result type

`InputRichMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| rtl | flags.0?true | flags.0 | — |  |
| noautolink | flags.1?true | flags.1 | — |  |
| markdown | string | — | — |  |
| files | flags.2?Vector<InputRichFile> | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| rtl | 0 | Controlled by `flags`; present when this bit is set. |
| noautolink | 1 | Controlled by `flags`; present when this bit is set. |
| files | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputRichMessageMarkdown
```

Public access: `miniproto.raw.types.InputRichMessageMarkdown`.

## Result family

[`InputRichMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-rich-message.md)

## Relationships

- Result family: [`InputRichMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-rich-message.md)
- Related constructors: [`inputRichMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-rich-message.md), [`inputRichMessageHTML`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-rich-message-html.md)
- Accepted by: [`ephemeral.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/ephemeral/edit-message.md), [`ephemeral.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/ephemeral/send-message.md), [`messages.composeRichMessageWithAI()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/compose-rich-message-with-ai.md), [`messages.editInlineBotMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-inline-bot-message.md), [`messages.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-message.md), [`messages.saveDraft()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-draft.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`messages.translateRichMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/translate-rich-message.md), [`inputBotInlineMessageRichMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-rich-message.md), [`inputSendMessageRichMessageDraftAction`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-send-message-rich-message-draft-action.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
