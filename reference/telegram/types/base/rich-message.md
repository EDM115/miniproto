# richMessage

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/rich-message/

## Signature

```tl
richMessage#baf39d8b flags:# rtl:flags.0?true part:flags.1?true blocks:Vector<PageBlock> photos:Vector<Photo> documents:Vector<Document> = RichMessage;
```

## Result type

`RichMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| rtl | flags.0?true | flags.0 | — |  |
| part | flags.1?true | flags.1 | — |  |
| blocks | Vector<PageBlock> | — | — |  |
| photos | Vector<Photo> | — | — |  |
| documents | Vector<Document> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| rtl | 0 | Controlled by `flags`; present when this bit is set. |
| part | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import RichMessage
```

Public access: `miniproto.raw.types.RichMessage`.

## Result family

[`RichMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/rich-message.md)

## Relationships

- Result family: [`RichMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/rich-message.md)
- Accepted by: [`botInlineMessageRichMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-rich-message.md), [`draftMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/draft-message.md), [`ephemeralMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/ephemeral-message.md), [`message`](https://edm115.github.io/miniproto/reference/telegram/types/base/message.md), [`messages.composedRichMessageWithAI`](https://edm115.github.io/miniproto/reference/telegram/types/messages/composed-rich-message-with-ai.md), [`messages.translatedRichMessage`](https://edm115.github.io/miniproto/reference/telegram/types/messages/translated-rich-message.md), [`sendMessageRichMessageDraftAction`](https://edm115.github.io/miniproto/reference/telegram/types/base/send-message-rich-message-draft-action.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
