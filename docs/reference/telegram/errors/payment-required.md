---
title: "PAYMENT_REQUIRED"
description: "Payment is required for this action, see [here &raquo;](https://core.telegram.org/api/gifts) for more info."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PAYMENT_REQUIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Payment is required for this action, see [here &raquo;](https://core.telegram.org/api/gifts) for more info.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.transferStarGift()`](/reference/telegram/functions/payments/transfer-star-gift/), [`payments.upgradeStarGift()`](/reference/telegram/functions/payments/upgrade-star-gift/)

## Python error class

```python
from miniproto.errors import PaymentRequired
```

Public access: `miniproto.errors.PaymentRequired`.

[Schema sources](/reference/telegram/#provenance)
