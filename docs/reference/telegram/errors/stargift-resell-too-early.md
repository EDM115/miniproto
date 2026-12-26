---
title: "STARGIFT_RESELL_TOO_EARLY_%d"
description: "You will be able to resell this gift in %d seconds."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STARGIFT_RESELL_TOO_EARLY_%d"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You will be able to resell this gift in %d seconds.

## Error details

- code: 400
- parameterized: yes
- mapped methods: [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/)

## Python error class

```python
from miniproto.errors import StargiftResellTooEarly
```

Public access: `miniproto.errors.StargiftResellTooEarly`.

[Schema sources](/reference/telegram/#provenance)
