# messages.votesList

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/votes-list/

## Signature

```tl
messages.votesList#4899484e flags:# count:int votes:Vector<MessagePeerVote> chats:Vector<Chat> users:Vector<User> next_offset:flags.0?string = messages.VotesList;
```

## Result type

`messages.VotesList`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| count | int | — | — |  |
| votes | Vector<MessagePeerVote> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |
| next_offset | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesVotesList
```

Public access: `miniproto.raw.types.MessagesVotesList`.

## Result family

[`messages.VotesList`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-votes-list.md)

## Relationships

- Result family: [`messages.VotesList`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-votes-list.md)
- Returned by: [`messages.getPollVotes()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-poll-votes.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
