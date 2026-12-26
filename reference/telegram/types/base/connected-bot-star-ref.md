# connectedBotStarRef

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/connected-bot-star-ref/

## Signature

```tl
connectedBotStarRef#19a13f71 flags:# revoked:flags.1?true url:string date:int bot_id:long commission_permille:int duration_months:flags.0?int participants:long revenue:long = ConnectedBotStarRef;
```

## Result type

`ConnectedBotStarRef`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| revoked | flags.1?true | flags.1 | — |  |
| url | string | — | — |  |
| date | int | — | — |  |
| bot_id | long | — | — |  |
| commission_permille | int | — | — |  |
| duration_months | flags.0?int | flags.0 | — |  |
| participants | long | — | — |  |
| revenue | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| revoked | 1 | Controlled by `flags`; present when this bit is set. |
| duration_months | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ConnectedBotStarRef
```

Public access: `miniproto.raw.types.ConnectedBotStarRef`.

## Result family

[`ConnectedBotStarRef`](https://edm115.github.io/miniproto/reference/telegram/types/results/connected-bot-star-ref.md)

## Relationships

- Result family: [`ConnectedBotStarRef`](https://edm115.github.io/miniproto/reference/telegram/types/results/connected-bot-star-ref.md)
- Accepted by: [`payments.connectedStarRefBots`](https://edm115.github.io/miniproto/reference/telegram/types/payments/connected-star-ref-bots.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
