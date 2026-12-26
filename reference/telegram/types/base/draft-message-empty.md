# draftMessageEmpty

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/draft-message-empty/

## Signature

```tl
draftMessageEmpty#22c44bc8 flags:# date:flags.0?int ai_style:flags.1?InputAiComposeStyle = DraftMessage;
```

## Result type

`DraftMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| date | flags.0?int | flags.0 | — |  |
| ai_style | flags.1?InputAiComposeStyle | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| date | 0 | Controlled by `flags`; present when this bit is set. |
| ai_style | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import DraftMessageEmpty
```

Public access: `miniproto.raw.types.DraftMessageEmpty`.

## Result family

[`DraftMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/draft-message.md)

## Relationships

- Result family: [`DraftMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/draft-message.md)
- Related constructors: [`draftMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/draft-message.md)
- Accepted by: [`dialog`](https://edm115.github.io/miniproto/reference/telegram/types/base/dialog.md), [`forumTopic`](https://edm115.github.io/miniproto/reference/telegram/types/base/forum-topic.md), [`monoForumDialog`](https://edm115.github.io/miniproto/reference/telegram/types/base/mono-forum-dialog.md), [`updateDraftMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-draft-message.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
