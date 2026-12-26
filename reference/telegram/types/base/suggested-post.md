# suggestedPost

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/suggested-post/

## Signature

```tl
suggestedPost#0e8e37e5 flags:# accepted:flags.1?true rejected:flags.2?true price:flags.3?StarsAmount schedule_date:flags.0?int = SuggestedPost;
```

## Result type

`SuggestedPost`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| accepted | flags.1?true | flags.1 | — |  |
| rejected | flags.2?true | flags.2 | — |  |
| price | flags.3?StarsAmount | flags.3 | — |  |
| schedule_date | flags.0?int | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| accepted | 1 | Controlled by `flags`; present when this bit is set. |
| rejected | 2 | Controlled by `flags`; present when this bit is set. |
| price | 3 | Controlled by `flags`; present when this bit is set. |
| schedule_date | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import SuggestedPost
```

Public access: `miniproto.raw.types.SuggestedPost`.

## Result family

[`SuggestedPost`](https://edm115.github.io/miniproto/reference/telegram/types/results/suggested-post.md)

## Relationships

- Result family: [`SuggestedPost`](https://edm115.github.io/miniproto/reference/telegram/types/results/suggested-post.md)
- Accepted by: [`messages.forwardMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/forward-messages.md), [`messages.saveDraft()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-draft.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`draftMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/draft-message.md), [`message`](https://edm115.github.io/miniproto/reference/telegram/types/base/message.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
