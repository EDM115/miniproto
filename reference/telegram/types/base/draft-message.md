# draftMessage

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/draft-message/

## Signature

```tl
draftMessage#9cb1d4fa flags:# no_webpage:flags.1?true invert_media:flags.6?true reply_to:flags.4?InputReplyTo message:string entities:flags.3?Vector<MessageEntity> media:flags.5?InputMedia date:int effect:flags.7?long suggested_post:flags.8?SuggestedPost rich_message:flags.9?RichMessage ai_style:flags.10?InputAiComposeStyle = DraftMessage;
```

## Result type

`DraftMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| no_webpage | flags.1?true | flags.1 | — |  |
| invert_media | flags.6?true | flags.6 | — |  |
| reply_to | flags.4?InputReplyTo | flags.4 | — |  |
| message | string | — | — |  |
| entities | flags.3?Vector<MessageEntity> | flags.3 | — |  |
| media | flags.5?InputMedia | flags.5 | — |  |
| date | int | — | — |  |
| effect | flags.7?long | flags.7 | — |  |
| suggested_post | flags.8?SuggestedPost | flags.8 | — |  |
| rich_message | flags.9?RichMessage | flags.9 | — |  |
| ai_style | flags.10?InputAiComposeStyle | flags.10 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| no_webpage | 1 | Controlled by `flags`; present when this bit is set. |
| invert_media | 6 | Controlled by `flags`; present when this bit is set. |
| reply_to | 4 | Controlled by `flags`; present when this bit is set. |
| entities | 3 | Controlled by `flags`; present when this bit is set. |
| media | 5 | Controlled by `flags`; present when this bit is set. |
| effect | 7 | Controlled by `flags`; present when this bit is set. |
| suggested_post | 8 | Controlled by `flags`; present when this bit is set. |
| rich_message | 9 | Controlled by `flags`; present when this bit is set. |
| ai_style | 10 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import DraftMessage
```

Public access: `miniproto.raw.types.DraftMessage`.

## Result family

[`DraftMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/draft-message.md)

## Relationships

- Result family: [`DraftMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/draft-message.md)
- Related constructors: [`draftMessageEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/draft-message-empty.md)
- Accepted by: [`dialog`](https://edm115.github.io/miniproto/reference/telegram/types/base/dialog.md), [`forumTopic`](https://edm115.github.io/miniproto/reference/telegram/types/base/forum-topic.md), [`monoForumDialog`](https://edm115.github.io/miniproto/reference/telegram/types/base/mono-forum-dialog.md), [`updateDraftMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-draft-message.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
