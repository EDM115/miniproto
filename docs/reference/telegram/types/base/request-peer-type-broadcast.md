---
title: "requestPeerTypeBroadcast"
description: "Telegram type requestPeerTypeBroadcast returning RequestPeerType."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "requestPeerTypeBroadcast"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x339bef6c"
---

## Signature

```tl
requestPeerTypeBroadcast#339bef6c flags:# creator:flags.0?true has_username:flags.3?Bool user_admin_rights:flags.1?ChatAdminRights bot_admin_rights:flags.2?ChatAdminRights = RequestPeerType;
```

## Result type

`RequestPeerType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| creator | flags.0?true | flags.0 | — |  |
| has_username | flags.3?Bool | flags.3 | — |  |
| user_admin_rights | flags.1?ChatAdminRights | flags.1 | — |  |
| bot_admin_rights | flags.2?ChatAdminRights | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| creator | 0 | Controlled by `flags`; present when this bit is set. |
| has_username | 3 | Controlled by `flags`; present when this bit is set. |
| user_admin_rights | 1 | Controlled by `flags`; present when this bit is set. |
| bot_admin_rights | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import RequestPeerTypeBroadcast
```

Public access: `miniproto.raw.types.RequestPeerTypeBroadcast`.

## Result family

[`RequestPeerType`](/reference/telegram/types/results/request-peer-type/)

## Relationships

- Result family: [`RequestPeerType`](/reference/telegram/types/results/request-peer-type/)
- Related constructors: [`requestPeerTypeChat`](/reference/telegram/types/base/request-peer-type-chat/), [`requestPeerTypeCreateBot`](/reference/telegram/types/base/request-peer-type-create-bot/), [`requestPeerTypeUser`](/reference/telegram/types/base/request-peer-type-user/)
- Accepted by: [`buttonTypeRequestPeer`](/reference/telegram/types/base/button-type-request-peer/), [`inputButtonTypeRequestPeer`](/reference/telegram/types/base/input-button-type-request-peer/)

[Schema sources](/reference/telegram/#provenance)
