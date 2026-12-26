---
title: "STARGIFT_TRANSFER_TOO_EARLY_%d"
description: "You cannot transfer this gift yet, wait %d seconds."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STARGIFT_TRANSFER_TOO_EARLY_%d"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You cannot transfer this gift yet, wait %d seconds.

## Error details

- code: 400
- parameterized: yes
- mapped methods: [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/), [`payments.transferStarGift()`](/reference/telegram/functions/payments/transfer-star-gift/)

## Python error class

```python
from miniproto.errors import StargiftTransferTooEarly
```

Public access: `miniproto.errors.StargiftTransferTooEarly`.

[Schema sources](/reference/telegram/#provenance)
