---
title: "messagePeerReaction"
description: "Telegram type messagePeerReaction returning MessagePeerReaction."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messagePeerReaction"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x8c79b63c"
---

## Signature

```tl
messagePeerReaction#8c79b63c flags:# big:flags.0?true unread:flags.1?true my:flags.2?true peer_id:Peer date:int reaction:Reaction = MessagePeerReaction;
```

## Result type

`MessagePeerReaction`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| big | flags.0?true | flags.0 | — |  |
| unread | flags.1?true | flags.1 | — |  |
| my | flags.2?true | flags.2 | — |  |
| peer_id | Peer | — | — |  |
| date | int | — | — |  |
| reaction | Reaction | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| big | 0 | Controlled by `flags`; present when this bit is set. |
| unread | 1 | Controlled by `flags`; present when this bit is set. |
| my | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagePeerReaction
```

Public access: `miniproto.raw.types.MessagePeerReaction`.

## Result family

[`MessagePeerReaction`](/reference/telegram/types/results/message-peer-reaction/)

## Relationships

- Result family: [`MessagePeerReaction`](/reference/telegram/types/results/message-peer-reaction/)
- Accepted by: [`messageReactions`](/reference/telegram/types/base/message-reactions/), [`messages.messageReactionsList`](/reference/telegram/types/messages/message-reactions-list/)

[Schema sources](/reference/telegram/#provenance)
