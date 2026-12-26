---
title: "PRICING_CHAT_INVALID"
description: "The pricing for the [subscription](https://core.telegram.org/api/subscriptions) is invalid, the maximum price is specified in the [`stars_subscription_amount_max` config key &raquo;](https://core.telegram.org/api/config#stars-subscription-amount-max)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PRICING_CHAT_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The pricing for the [subscription](https://core.telegram.org/api/subscriptions) is invalid, the maximum price is specified in the [`stars_subscription_amount_max` config key &raquo;](https://core.telegram.org/api/config#stars-subscription-amount-max).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.exportChatInvite()`](/reference/telegram/functions/messages/export-chat-invite/)

## Python error class

```python
from miniproto.errors import PricingChatInvalid
```

Public access: `miniproto.errors.PricingChatInvalid`.

[Schema sources](/reference/telegram/#provenance)
