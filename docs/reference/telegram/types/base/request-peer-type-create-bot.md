---
title: "requestPeerTypeCreateBot"
description: "Telegram type requestPeerTypeCreateBot returning RequestPeerType."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "requestPeerTypeCreateBot"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x3e81e078"
---

## Signature

```tl
requestPeerTypeCreateBot#3e81e078 flags:# bot_managed:flags.0?true suggested_name:flags.1?string suggested_username:flags.2?string = RequestPeerType;
```

## Result type

`RequestPeerType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| bot_managed | flags.0?true | flags.0 | — |  |
| suggested_name | flags.1?string | flags.1 | — |  |
| suggested_username | flags.2?string | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| bot_managed | 0 | Controlled by `flags`; present when this bit is set. |
| suggested_name | 1 | Controlled by `flags`; present when this bit is set. |
| suggested_username | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import RequestPeerTypeCreateBot
```

Public access: `miniproto.raw.types.RequestPeerTypeCreateBot`.

## Result family

[`RequestPeerType`](/reference/telegram/types/results/request-peer-type/)

## Relationships

- Result family: [`RequestPeerType`](/reference/telegram/types/results/request-peer-type/)
- Related constructors: [`requestPeerTypeBroadcast`](/reference/telegram/types/base/request-peer-type-broadcast/), [`requestPeerTypeChat`](/reference/telegram/types/base/request-peer-type-chat/), [`requestPeerTypeUser`](/reference/telegram/types/base/request-peer-type-user/)
- Accepted by: [`buttonTypeRequestPeer`](/reference/telegram/types/base/button-type-request-peer/), [`inputButtonTypeRequestPeer`](/reference/telegram/types/base/input-button-type-request-peer/)

[Schema sources](/reference/telegram/#provenance)
