# messages.affectedMessages

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/affected-messages/

## Signature

```tl
messages.affectedMessages#84d19185 pts:int pts_count:int = messages.AffectedMessages;
```

## Result type

`messages.AffectedMessages`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| pts | int | — | — |  |
| pts_count | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesAffectedMessages
```

Public access: `miniproto.raw.types.MessagesAffectedMessages`.

## Result family

[`messages.AffectedMessages`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-affected-messages.md)

## Relationships

- Result family: [`messages.AffectedMessages`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-affected-messages.md)
- Returned by: [`channels.deleteMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/delete-messages.md), [`messages.deleteMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/delete-messages.md), [`messages.readHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/read-history.md), [`messages.readMessageContents()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/read-message-contents.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
