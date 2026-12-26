# messagePeerVoteMultiple

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/message-peer-vote-multiple/

## Signature

```tl
messagePeerVoteMultiple#4628f6e6 peer:Peer options:Vector<bytes> date:int = MessagePeerVote;
```

## Result type

`MessagePeerVote`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | Peer | — | — |  |
| options | Vector<bytes> | — | — |  |
| date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagePeerVoteMultiple
```

Public access: `miniproto.raw.types.MessagePeerVoteMultiple`.

## Result family

[`MessagePeerVote`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-peer-vote.md)

## Relationships

- Result family: [`MessagePeerVote`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-peer-vote.md)
- Related constructors: [`messagePeerVote`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-peer-vote.md), [`messagePeerVoteInputOption`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-peer-vote-input-option.md)
- Accepted by: [`messages.votesList`](https://edm115.github.io/miniproto/reference/telegram/types/messages/votes-list.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
