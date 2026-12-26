---
title: "stories.peerStories"
description: "Telegram type stories.peerStories returning stories.PeerStories."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "stories.peerStories"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "stories"
layer: 238
schema_source: "tdlib"
constructor_id: "0xcae68768"
---

## Signature

```tl
stories.peerStories#cae68768 stories:PeerStories chats:Vector<Chat> users:Vector<User> = stories.PeerStories;
```

## Result type

`stories.PeerStories`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| stories | PeerStories | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import StoriesPeerStories
```

Public access: `miniproto.raw.types.StoriesPeerStories`.

## Result family

[`stories.PeerStories`](/reference/telegram/types/results/stories-peer-stories/)

## Relationships

- Result family: [`stories.PeerStories`](/reference/telegram/types/results/stories-peer-stories/)
- Returned by: [`stories.getPeerStories()`](/reference/telegram/functions/stories/get-peer-stories/)

[Schema sources](/reference/telegram/#provenance)
