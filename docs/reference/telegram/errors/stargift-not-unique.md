---
title: "STARGIFT_NOT_UNIQUE"
description: "You can't transfer a non-collectible gift."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STARGIFT_NOT_UNIQUE"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't transfer a non-collectible gift.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/), [`payments.transferStarGift()`](/reference/telegram/functions/payments/transfer-star-gift/)

## Python error class

```python
from miniproto.errors import StargiftNotUnique
```

Public access: `miniproto.errors.StargiftNotUnique`.

[Schema sources](/reference/telegram/#provenance)
