---
title: "STARGIFT_RESELL_CURRENCY_NOT_ALLOWED"
description: "You can't buy the gift using the specified currency (i.e. trying to pay in Stars for TON gifts)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STARGIFT_RESELL_CURRENCY_NOT_ALLOWED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't buy the gift using the specified currency (i.e. trying to pay in Stars for TON gifts).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/)

## Python error class

```python
from miniproto.errors import StargiftResellCurrencyNotAllowed
```

Public access: `miniproto.errors.StargiftResellCurrencyNotAllowed`.

[Schema sources](/reference/telegram/#provenance)
