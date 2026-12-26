---
title: "FORM_UNSUPPORTED"
description: "Please update your client."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:FORM_UNSUPPORTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Please update your client.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.sendPaymentForm()`](/reference/telegram/functions/payments/send-payment-form/), [`payments.sendStarsForm()`](/reference/telegram/functions/payments/send-stars-form/)

## Python error class

```python
from miniproto.errors import FormUnsupported
```

Public access: `miniproto.errors.FormUnsupported`.

[Schema sources](/reference/telegram/#provenance)
