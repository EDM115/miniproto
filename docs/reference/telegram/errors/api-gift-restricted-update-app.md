---
title: "API_GIFT_RESTRICTED_UPDATE_APP"
description: "Please update the app to access the gift API."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:API_GIFT_RESTRICTED_UPDATE_APP"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Please update the app to access the gift API.

## Error details

- code: 406
- parameterized: no
- mapped methods: [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/), [`payments.sendStarsForm()`](/reference/telegram/functions/payments/send-stars-form/)

## Python error class

```python
from miniproto.errors import ApiGiftRestrictedUpdateApp
```

Public access: `miniproto.errors.ApiGiftRestrictedUpdateApp`.

[Schema sources](/reference/telegram/#provenance)
