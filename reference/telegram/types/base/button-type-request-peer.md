# buttonTypeRequestPeer

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/button-type-request-peer/

## Signature

```tl
buttonTypeRequestPeer#4f58a237 flags:# button_id:int peer_type:RequestPeerType max_quantity:int = ButtonType;
```

## Result type

`ButtonType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| button_id | int | — | — |  |
| peer_type | RequestPeerType | — | — |  |
| max_quantity | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import ButtonTypeRequestPeer
```

Public access: `miniproto.raw.types.ButtonTypeRequestPeer`.

## Result family

[`ButtonType`](https://edm115.github.io/miniproto/reference/telegram/types/results/button-type.md)

## Relationships

- Result family: [`ButtonType`](https://edm115.github.io/miniproto/reference/telegram/types/results/button-type.md)
- Related constructors: [`buttonTypeDefault`](https://edm115.github.io/miniproto/reference/telegram/types/base/button-type-default.md), [`buttonTypeRequestGeoLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/button-type-request-geo-location.md), [`buttonTypeRequestPhone`](https://edm115.github.io/miniproto/reference/telegram/types/base/button-type-request-phone.md), [`buttonTypeRequestPoll`](https://edm115.github.io/miniproto/reference/telegram/types/base/button-type-request-poll.md), [`buttonTypeSimpleWebView`](https://edm115.github.io/miniproto/reference/telegram/types/base/button-type-simple-web-view.md), [`inputButtonTypeRequestPeer`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-button-type-request-peer.md)
- Accepted by: [`keyboardButton`](https://edm115.github.io/miniproto/reference/telegram/types/base/keyboard-button.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
