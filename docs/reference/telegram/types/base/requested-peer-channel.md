---
title: "requestedPeerChannel"
description: "Telegram type requestedPeerChannel returning RequestedPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "requestedPeerChannel"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x8ba403e4"
---

## Signature

```tl
requestedPeerChannel#8ba403e4 flags:# channel_id:long title:flags.0?string username:flags.1?string photo:flags.2?Photo = RequestedPeer;
```

## Result type

`RequestedPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| channel_id | long | — | — |  |
| title | flags.0?string | flags.0 | — |  |
| username | flags.1?string | flags.1 | — |  |
| photo | flags.2?Photo | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| title | 0 | Controlled by `flags`; present when this bit is set. |
| username | 1 | Controlled by `flags`; present when this bit is set. |
| photo | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import RequestedPeerChannel
```

Public access: `miniproto.raw.types.RequestedPeerChannel`.

## Result family

[`RequestedPeer`](/reference/telegram/types/results/requested-peer/)

## Relationships

- Result family: [`RequestedPeer`](/reference/telegram/types/results/requested-peer/)
- Related constructors: [`requestedPeerChat`](/reference/telegram/types/base/requested-peer-chat/), [`requestedPeerUser`](/reference/telegram/types/base/requested-peer-user/)
- Accepted by: [`messageActionRequestedPeerSentMe`](/reference/telegram/types/base/message-action-requested-peer-sent-me/)

[Schema sources](/reference/telegram/#provenance)
