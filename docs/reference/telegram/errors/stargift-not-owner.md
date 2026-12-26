---
title: "STARGIFT_NOT_OWNER"
description: "You're not the owner of the gift you trying to transfer."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STARGIFT_NOT_OWNER"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You're not the owner of the gift you trying to transfer.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/), [`payments.transferStarGift()`](/reference/telegram/functions/payments/transfer-star-gift/)

## Python error class

```python
from miniproto.errors import StargiftNotOwner
```

Public access: `miniproto.errors.StargiftNotOwner`.

[Schema sources](/reference/telegram/#provenance)
