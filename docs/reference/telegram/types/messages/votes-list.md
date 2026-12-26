---
title: "messages.votesList"
description: "Telegram type messages.votesList returning messages.VotesList."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.votesList"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4899484e"
---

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

[`messages.VotesList`](/reference/telegram/types/results/messages-votes-list/)

## Relationships

- Result family: [`messages.VotesList`](/reference/telegram/types/results/messages-votes-list/)
- Returned by: [`messages.getPollVotes()`](/reference/telegram/functions/messages/get-poll-votes/)

[Schema sources](/reference/telegram/#provenance)
