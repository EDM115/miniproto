---
title: "CURRENCY_TOTAL_AMOUNT_INVALID"
description: "The total amount of all prices is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CURRENCY_TOTAL_AMOUNT_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The total amount of all prices is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`payments.exportInvoice()`](/reference/telegram/functions/payments/export-invoice/)

## Python error class

```python
from miniproto.errors import CurrencyTotalAmountInvalid
```

Public access: `miniproto.errors.CurrencyTotalAmountInvalid`.

[Schema sources](/reference/telegram/#provenance)
