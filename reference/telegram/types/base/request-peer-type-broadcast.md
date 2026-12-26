# requestPeerTypeBroadcast

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/request-peer-type-broadcast/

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

[`RequestPeerType`](https://edm115.github.io/miniproto/reference/telegram/types/results/request-peer-type.md)

## Relationships

- Result family: [`RequestPeerType`](https://edm115.github.io/miniproto/reference/telegram/types/results/request-peer-type.md)
- Related constructors: [`requestPeerTypeChat`](https://edm115.github.io/miniproto/reference/telegram/types/base/request-peer-type-chat.md), [`requestPeerTypeCreateBot`](https://edm115.github.io/miniproto/reference/telegram/types/base/request-peer-type-create-bot.md), [`requestPeerTypeUser`](https://edm115.github.io/miniproto/reference/telegram/types/base/request-peer-type-user.md)
- Accepted by: [`buttonTypeRequestPeer`](https://edm115.github.io/miniproto/reference/telegram/types/base/button-type-request-peer.md), [`inputButtonTypeRequestPeer`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-button-type-request-peer.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
