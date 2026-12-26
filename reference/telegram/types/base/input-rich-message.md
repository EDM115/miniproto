# inputRichMessage

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-rich-message/

## Signature

```tl
inputRichMessage#e4c449fc flags:# rtl:flags.0?true noautolink:flags.1?true blocks:Vector<PageBlock> photos:flags.2?Vector<InputPhoto> documents:flags.3?Vector<InputDocument> users:flags.4?Vector<InputUser> = InputRichMessage;
```

## Result type

`InputRichMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| rtl | flags.0?true | flags.0 | — |  |
| noautolink | flags.1?true | flags.1 | — |  |
| blocks | Vector<PageBlock> | — | — |  |
| photos | flags.2?Vector<InputPhoto> | flags.2 | — |  |
| documents | flags.3?Vector<InputDocument> | flags.3 | — |  |
| users | flags.4?Vector<InputUser> | flags.4 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| rtl | 0 | Controlled by `flags`; present when this bit is set. |
| noautolink | 1 | Controlled by `flags`; present when this bit is set. |
| photos | 2 | Controlled by `flags`; present when this bit is set. |
| documents | 3 | Controlled by `flags`; present when this bit is set. |
| users | 4 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputRichMessage
```

Public access: `miniproto.raw.types.InputRichMessage`.

## Result family

[`InputRichMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-rich-message.md)

## Relationships

- Result family: [`InputRichMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-rich-message.md)
- Related constructors: [`inputRichMessageHTML`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-rich-message-html.md), [`inputRichMessageMarkdown`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-rich-message-markdown.md)
- Accepted by: [`ephemeral.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/ephemeral/edit-message.md), [`ephemeral.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/ephemeral/send-message.md), [`messages.composeRichMessageWithAI()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/compose-rich-message-with-ai.md), [`messages.editInlineBotMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-inline-bot-message.md), [`messages.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-message.md), [`messages.saveDraft()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-draft.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`messages.translateRichMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/translate-rich-message.md), [`inputBotInlineMessageRichMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-rich-message.md), [`inputSendMessageRichMessageDraftAction`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-send-message-rich-message-draft-action.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
