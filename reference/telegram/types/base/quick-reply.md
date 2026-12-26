# quickReply

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/quick-reply/

## Signature

```tl
quickReply#0697102b shortcut_id:int shortcut:string top_message:int count:int = QuickReply;
```

## Result type

`QuickReply`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| shortcut_id | int | — | — |  |
| shortcut | string | — | — |  |
| top_message | int | — | — |  |
| count | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import QuickReply
```

Public access: `miniproto.raw.types.QuickReply`.

## Result family

[`QuickReply`](https://edm115.github.io/miniproto/reference/telegram/types/results/quick-reply.md)

## Relationships

- Result family: [`QuickReply`](https://edm115.github.io/miniproto/reference/telegram/types/results/quick-reply.md)
- Accepted by: [`messages.quickReplies`](https://edm115.github.io/miniproto/reference/telegram/types/messages/quick-replies.md), [`updateNewQuickReply`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-new-quick-reply.md), [`updateQuickReplies`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-quick-replies.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
