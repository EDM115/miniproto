# help.premiumPromo

Source: https://edm115.github.io/miniproto/reference/telegram/types/help/premium-promo/

## Signature

```tl
help.premiumPromo#5334759c status_text:string status_entities:Vector<MessageEntity> video_sections:Vector<string> videos:Vector<Document> period_options:Vector<PremiumSubscriptionOption> users:Vector<User> = help.PremiumPromo;
```

## Result type

`help.PremiumPromo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| status_text | string | — | — |  |
| status_entities | Vector<MessageEntity> | — | — |  |
| video_sections | Vector<string> | — | — |  |
| videos | Vector<Document> | — | — |  |
| period_options | Vector<PremiumSubscriptionOption> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import HelpPremiumPromo
```

Public access: `miniproto.raw.types.HelpPremiumPromo`.

## Result family

[`help.PremiumPromo`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-premium-promo.md)

## Relationships

- Result family: [`help.PremiumPromo`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-premium-promo.md)
- Returned by: [`help.getPremiumPromo()`](https://edm115.github.io/miniproto/reference/telegram/functions/help/get-premium-promo.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
