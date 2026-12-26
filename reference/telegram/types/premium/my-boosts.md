# premium.myBoosts

Source: https://edm115.github.io/miniproto/reference/telegram/types/premium/my-boosts/

## Signature

```tl
premium.myBoosts#9ae228e2 my_boosts:Vector<MyBoost> chats:Vector<Chat> users:Vector<User> = premium.MyBoosts;
```

## Result type

`premium.MyBoosts`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| my_boosts | Vector<MyBoost> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PremiumMyBoosts
```

Public access: `miniproto.raw.types.PremiumMyBoosts`.

## Result family

[`premium.MyBoosts`](https://edm115.github.io/miniproto/reference/telegram/types/results/premium-my-boosts.md)

## Relationships

- Result family: [`premium.MyBoosts`](https://edm115.github.io/miniproto/reference/telegram/types/results/premium-my-boosts.md)
- Returned by: [`premium.applyBoost()`](https://edm115.github.io/miniproto/reference/telegram/functions/premium/apply-boost.md), [`premium.getMyBoosts()`](https://edm115.github.io/miniproto/reference/telegram/functions/premium/get-my-boosts.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
