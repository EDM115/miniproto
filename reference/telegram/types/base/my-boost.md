# myBoost

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/my-boost/

## Signature

```tl
myBoost#c448415c flags:# slot:int peer:flags.0?Peer date:int expires:int cooldown_until_date:flags.1?int = MyBoost;
```

## Result type

`MyBoost`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| slot | int | — | — |  |
| peer | flags.0?Peer | flags.0 | — |  |
| date | int | — | — |  |
| expires | int | — | — |  |
| cooldown_until_date | flags.1?int | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| peer | 0 | Controlled by `flags`; present when this bit is set. |
| cooldown_until_date | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MyBoost
```

Public access: `miniproto.raw.types.MyBoost`.

## Result family

[`MyBoost`](https://edm115.github.io/miniproto/reference/telegram/types/results/my-boost.md)

## Relationships

- Result family: [`MyBoost`](https://edm115.github.io/miniproto/reference/telegram/types/results/my-boost.md)
- Accepted by: [`premium.myBoosts`](https://edm115.github.io/miniproto/reference/telegram/types/premium/my-boosts.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
