---
title: "FORM_EXPIRED"
description: "The form was generated more than 10 minutes ago and has expired, please re-generate it using [payments.getPaymentForm](https://core.telegram.org/method/payments.getPaymentForm) and pass the new `form_id`."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:FORM_EXPIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The form was generated more than 10 minutes ago and has expired, please re-generate it using [payments.getPaymentForm](https://core.telegram.org/method/payments.getPaymentForm) and pass the new `form_id`.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.sendStarsForm()`](/reference/telegram/functions/payments/send-stars-form/)

## Python error class

```python
from miniproto.errors import FormExpired
```

Public access: `miniproto.errors.FormExpired`.

[Schema sources](/reference/telegram/#provenance)
