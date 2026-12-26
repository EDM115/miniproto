---
title: "USER_GIFT_UNAVAILABLE"
description: "Gifts are not available in the current region ([stars_gifts_enabled](https://core.telegram.org/api/config#stars-gifts-enabled) is equal to false)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:USER_GIFT_UNAVAILABLE"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Gifts are not available in the current region ([stars_gifts_enabled](https://core.telegram.org/api/config#stars-gifts-enabled) is equal to false).

## Error details

- code: 400
- parameterized: no
- mapped methods: `payments.canPurchasePremium` (unavailable in this API snapshot), [`payments.getStarsGiftOptions()`](/reference/telegram/functions/payments/get-stars-gift-options/)

## Python error class

```python
from miniproto.errors import UserGiftUnavailable
```

Public access: `miniproto.errors.UserGiftUnavailable`.

[Schema sources](/reference/telegram/#provenance)
