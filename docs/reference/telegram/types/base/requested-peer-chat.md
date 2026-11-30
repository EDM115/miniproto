---
title: "requestedPeerChat"
description: "Telegram type requestedPeerChat returning RequestedPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "requestedPeerChat"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x7307544f"
---

## Signature

```tl
requestedPeerChat#7307544f flags:# chat_id:long title:flags.0?string photo:flags.2?Photo = RequestedPeer;
```

## Result type

`RequestedPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| chat_id | long | — | — |  |
| title | flags.0?string | flags.0 | — |  |
| photo | flags.2?Photo | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| title | 0 | Controlled by `flags`; present when this bit is set. |
| photo | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import RequestedPeerChat
```

Public access: `miniproto.raw.types.RequestedPeerChat`.

## Result family

[`RequestedPeer`](/reference/telegram/types/results/requested-peer/)

## Relationships

- Result family: [`RequestedPeer`](/reference/telegram/types/results/requested-peer/)
- Related constructors: [`requestedPeerChannel`](/reference/telegram/types/base/requested-peer-channel/), [`requestedPeerUser`](/reference/telegram/types/base/requested-peer-user/)
- Accepted by: [`messageActionRequestedPeerSentMe`](/reference/telegram/types/base/message-action-requested-peer-sent-me/)

[Schema sources](/reference/telegram/#provenance)
