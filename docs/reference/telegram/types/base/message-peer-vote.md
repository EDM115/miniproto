---
title: "messagePeerVote"
description: "Telegram type messagePeerVote returning MessagePeerVote."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messagePeerVote"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xb6cc2d5c"
---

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

[`MessagePeerVote`](/reference/telegram/types/results/message-peer-vote/)

## Relationships

- Result family: [`MessagePeerVote`](/reference/telegram/types/results/message-peer-vote/)
- Related constructors: [`messagePeerVoteInputOption`](/reference/telegram/types/base/message-peer-vote-input-option/), [`messagePeerVoteMultiple`](/reference/telegram/types/base/message-peer-vote-multiple/)
- Accepted by: [`messages.votesList`](/reference/telegram/types/messages/votes-list/)

[Schema sources](/reference/telegram/#provenance)
