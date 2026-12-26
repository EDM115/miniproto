---
title: "STARGIFT_ALREADY_CONVERTED"
description: "The specified star gift was already converted to Stars."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STARGIFT_ALREADY_CONVERTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified star gift was already converted to Stars.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/), [`payments.upgradeStarGift()`](/reference/telegram/functions/payments/upgrade-star-gift/)

## Python error class

```python
from miniproto.errors import StargiftAlreadyConverted
```

Public access: `miniproto.errors.StargiftAlreadyConverted`.

[Schema sources](/reference/telegram/#provenance)
