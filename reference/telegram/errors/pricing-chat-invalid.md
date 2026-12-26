# PRICING_CHAT_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/pricing-chat-invalid/

The pricing for the [subscription](https://core.telegram.org/api/subscriptions) is invalid, the maximum price is specified in the [`stars_subscription_amount_max` config key &raquo;](https://core.telegram.org/api/config#stars-subscription-amount-max).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.exportChatInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/export-chat-invite.md)

## Python error class

```python
from miniproto.errors import PricingChatInvalid
```

Public access: `miniproto.errors.PricingChatInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
