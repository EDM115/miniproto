---
title: "messagePeerVoteInputOption"
description: "Telegram type messagePeerVoteInputOption returning MessagePeerVote."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messagePeerVoteInputOption"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x74cda504"
---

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

[`MessagePeerVote`](/reference/telegram/types/results/message-peer-vote/)

## Relationships

- Result family: [`MessagePeerVote`](/reference/telegram/types/results/message-peer-vote/)
- Related constructors: [`messagePeerVote`](/reference/telegram/types/base/message-peer-vote/), [`messagePeerVoteMultiple`](/reference/telegram/types/base/message-peer-vote-multiple/)
- Accepted by: [`messages.votesList`](/reference/telegram/types/messages/votes-list/)

[Schema sources](/reference/telegram/#provenance)
