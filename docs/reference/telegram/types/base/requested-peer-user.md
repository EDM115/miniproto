---
title: "requestedPeerUser"
description: "Telegram type requestedPeerUser returning RequestedPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "requestedPeerUser"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xd62ff46a"
---

## Signature

```tl
requestedPeerUser#d62ff46a flags:# user_id:long first_name:flags.0?string last_name:flags.0?string username:flags.1?string photo:flags.2?Photo = RequestedPeer;
```

## Result type

`RequestedPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| user_id | long | — | — |  |
| first_name | flags.0?string | flags.0 | — |  |
| last_name | flags.0?string | flags.0 | — |  |
| username | flags.1?string | flags.1 | — |  |
| photo | flags.2?Photo | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| first_name | 0 | Controlled by `flags`; present when this bit is set. |
| last_name | 0 | Controlled by `flags`; present when this bit is set. |
| username | 1 | Controlled by `flags`; present when this bit is set. |
| photo | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import RequestedPeerUser
```

Public access: `miniproto.raw.types.RequestedPeerUser`.

## Result family

[`RequestedPeer`](/reference/telegram/types/results/requested-peer/)

## Relationships

- Result family: [`RequestedPeer`](/reference/telegram/types/results/requested-peer/)
- Related constructors: [`requestedPeerChannel`](/reference/telegram/types/base/requested-peer-channel/), [`requestedPeerChat`](/reference/telegram/types/base/requested-peer-chat/)
- Accepted by: [`messageActionRequestedPeerSentMe`](/reference/telegram/types/base/message-action-requested-peer-sent-me/)

[Schema sources](/reference/telegram/#provenance)
