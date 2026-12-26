---
title: "CHARGE_ALREADY_REFUNDED"
description: "The transaction was already refunded."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHARGE_ALREADY_REFUNDED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The transaction was already refunded.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.refundStarsCharge()`](/reference/telegram/functions/payments/refund-stars-charge/)

## Python error class

```python
from miniproto.errors import ChargeAlreadyRefunded
```

Public access: `miniproto.errors.ChargeAlreadyRefunded`.

[Schema sources](/reference/telegram/#provenance)
