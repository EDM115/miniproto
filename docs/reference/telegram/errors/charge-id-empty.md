---
title: "CHARGE_ID_EMPTY"
description: "The specified charge_id is empty."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHARGE_ID_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified charge_id is empty.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.refundStarsCharge()`](/reference/telegram/functions/payments/refund-stars-charge/)

## Python error class

```python
from miniproto.errors import ChargeIdEmpty
```

Public access: `miniproto.errors.ChargeIdEmpty`.

[Schema sources](/reference/telegram/#provenance)
