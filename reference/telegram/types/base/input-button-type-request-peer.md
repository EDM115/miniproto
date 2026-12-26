# inputButtonTypeRequestPeer

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-button-type-request-peer/

## Signature

```tl
inputButtonTypeRequestPeer#3fe268fe flags:# name_requested:flags.0?true username_requested:flags.1?true photo_requested:flags.2?true button_id:int peer_type:RequestPeerType max_quantity:int = ButtonType;
```

## Result type

`ButtonType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| name_requested | flags.0?true | flags.0 | — |  |
| username_requested | flags.1?true | flags.1 | — |  |
| photo_requested | flags.2?true | flags.2 | — |  |
| button_id | int | — | — |  |
| peer_type | RequestPeerType | — | — |  |
| max_quantity | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| name_requested | 0 | Controlled by `flags`; present when this bit is set. |
| username_requested | 1 | Controlled by `flags`; present when this bit is set. |
| photo_requested | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputButtonTypeRequestPeer
```

Public access: `miniproto.raw.types.InputButtonTypeRequestPeer`.

## Result family

[`ButtonType`](https://edm115.github.io/miniproto/reference/telegram/types/results/button-type.md)

## Relationships

- Result family: [`ButtonType`](https://edm115.github.io/miniproto/reference/telegram/types/results/button-type.md)
- Related constructors: [`buttonTypeDefault`](https://edm115.github.io/miniproto/reference/telegram/types/base/button-type-default.md), [`buttonTypeRequestGeoLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/button-type-request-geo-location.md), [`buttonTypeRequestPeer`](https://edm115.github.io/miniproto/reference/telegram/types/base/button-type-request-peer.md), [`buttonTypeRequestPhone`](https://edm115.github.io/miniproto/reference/telegram/types/base/button-type-request-phone.md), [`buttonTypeRequestPoll`](https://edm115.github.io/miniproto/reference/telegram/types/base/button-type-request-poll.md), [`buttonTypeSimpleWebView`](https://edm115.github.io/miniproto/reference/telegram/types/base/button-type-simple-web-view.md)
- Accepted by: [`keyboardButton`](https://edm115.github.io/miniproto/reference/telegram/types/base/keyboard-button.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
