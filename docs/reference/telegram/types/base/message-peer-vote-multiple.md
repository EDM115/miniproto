---
title: "messagePeerVoteMultiple"
description: "Telegram type messagePeerVoteMultiple returning MessagePeerVote."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messagePeerVoteMultiple"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x4628f6e6"
---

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

[`MessagePeerVote`](/reference/telegram/types/results/message-peer-vote/)

## Relationships

- Result family: [`MessagePeerVote`](/reference/telegram/types/results/message-peer-vote/)
- Related constructors: [`messagePeerVote`](/reference/telegram/types/base/message-peer-vote/), [`messagePeerVoteInputOption`](/reference/telegram/types/base/message-peer-vote-input-option/)
- Accepted by: [`messages.votesList`](/reference/telegram/types/messages/votes-list/)

[Schema sources](/reference/telegram/#provenance)
