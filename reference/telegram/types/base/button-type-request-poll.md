# buttonTypeRequestPoll

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/button-type-request-poll/

## Signature

```tl
buttonTypeRequestPoll#aacfff84 flags:# quiz:flags.0?Bool = ButtonType;
```

## Result type

`ButtonType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| quiz | flags.0?Bool | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| quiz | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ButtonTypeRequestPoll
```

Public access: `miniproto.raw.types.ButtonTypeRequestPoll`.

## Result family

[`ButtonType`](https://edm115.github.io/miniproto/reference/telegram/types/results/button-type.md)

## Relationships

- Result family: [`ButtonType`](https://edm115.github.io/miniproto/reference/telegram/types/results/button-type.md)
- Related constructors: [`buttonTypeDefault`](https://edm115.github.io/miniproto/reference/telegram/types/base/button-type-default.md), [`buttonTypeRequestGeoLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/button-type-request-geo-location.md), [`buttonTypeRequestPeer`](https://edm115.github.io/miniproto/reference/telegram/types/base/button-type-request-peer.md), [`buttonTypeRequestPhone`](https://edm115.github.io/miniproto/reference/telegram/types/base/button-type-request-phone.md), [`buttonTypeSimpleWebView`](https://edm115.github.io/miniproto/reference/telegram/types/base/button-type-simple-web-view.md), [`inputButtonTypeRequestPeer`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-button-type-request-peer.md)
- Accepted by: [`keyboardButton`](https://edm115.github.io/miniproto/reference/telegram/types/base/keyboard-button.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
