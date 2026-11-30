---
title: "communityFull"
description: "Telegram type communityFull returning ChatFull."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "communityFull"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x706702fb"
---

## Signature

```tl
communityFull#706702fb flags:# id:long about:string chat_photo:Photo linked_peers:Vector<CommunityPeer> notify_settings:flags.3?PeerNotifySettings admins_count:flags.1?int kicked_count:flags.2?int peer_link_requests_pending:flags.0?int = ChatFull;
```

## Result type

`ChatFull`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| id | long | — | — |  |
| about | string | — | — |  |
| chat_photo | Photo | — | — |  |
| linked_peers | Vector<CommunityPeer> | — | — |  |
| notify_settings | flags.3?PeerNotifySettings | flags.3 | — |  |
| admins_count | flags.1?int | flags.1 | — |  |
| kicked_count | flags.2?int | flags.2 | — |  |
| peer_link_requests_pending | flags.0?int | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| notify_settings | 3 | Controlled by `flags`; present when this bit is set. |
| admins_count | 1 | Controlled by `flags`; present when this bit is set. |
| kicked_count | 2 | Controlled by `flags`; present when this bit is set. |
| peer_link_requests_pending | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import CommunityFull
```

Public access: `miniproto.raw.types.CommunityFull`.

## Result family

[`ChatFull`](/reference/telegram/types/results/chat-full/)

## Relationships

- Result family: [`ChatFull`](/reference/telegram/types/results/chat-full/)
- Related constructors: [`channelFull`](/reference/telegram/types/base/channel-full/), [`chatFull`](/reference/telegram/types/base/chat-full/)
- Accepted by: [`messages.chatFull`](/reference/telegram/types/messages/chat-full/)

[Schema sources](/reference/telegram/#provenance)
