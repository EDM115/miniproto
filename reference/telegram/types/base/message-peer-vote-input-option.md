# messagePeerVoteInputOption

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/message-peer-vote-input-option/

## Signature

```tl
messagePeerVoteInputOption#74cda504 peer:Peer date:int = MessagePeerVote;
```

## Result type

`MessagePeerVote`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | Peer | — | — |  |
| date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagePeerVoteInputOption
```

Public access: `miniproto.raw.types.MessagePeerVoteInputOption`.

## Result family

[`MessagePeerVote`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-peer-vote.md)

## Relationships

- Result family: [`MessagePeerVote`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-peer-vote.md)
- Related constructors: [`messagePeerVote`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-peer-vote.md), [`messagePeerVoteMultiple`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-peer-vote-multiple.md)
- Accepted by: [`messages.votesList`](https://edm115.github.io/miniproto/reference/telegram/types/messages/votes-list.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
