# messages.affectedHistory

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/affected-history/

## Signature

```tl
messages.affectedHistory#b45c69d1 pts:int pts_count:int offset:int = messages.AffectedHistory;
```

## Result type

`messages.AffectedHistory`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| pts | int | — | — |  |
| pts_count | int | — | — |  |
| offset | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesAffectedHistory
```

Public access: `miniproto.raw.types.MessagesAffectedHistory`.

## Result family

[`messages.AffectedHistory`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-affected-history.md)

## Relationships

- Result family: [`messages.AffectedHistory`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-affected-history.md)
- Returned by: [`channels.deleteParticipantHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/delete-participant-history.md), [`messages.deleteHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/delete-history.md), [`messages.deleteSavedHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/delete-saved-history.md), [`messages.deleteTopicHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/delete-topic-history.md), [`messages.readMentions()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/read-mentions.md), [`messages.readPollVotes()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/read-poll-votes.md), [`messages.readReactions()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/read-reactions.md), [`messages.unpinAllMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/unpin-all-messages.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
