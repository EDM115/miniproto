# messagePeerVote

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/message-peer-vote/

## Signature

```tl
messagePeerVote#b6cc2d5c peer:Peer option:bytes date:int = MessagePeerVote;
```

## Result type

`MessagePeerVote`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | Peer | — | — |  |
| option | bytes | — | — |  |
| date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagePeerVote
```

Public access: `miniproto.raw.types.MessagePeerVote`.

## Result family

[`MessagePeerVote`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-peer-vote.md)

## Relationships

- Result family: [`MessagePeerVote`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-peer-vote.md)
- Related constructors: [`messagePeerVoteInputOption`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-peer-vote-input-option.md), [`messagePeerVoteMultiple`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-peer-vote-multiple.md)
- Accepted by: [`messages.votesList`](https://edm115.github.io/miniproto/reference/telegram/types/messages/votes-list.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
