---
title: "PAYMENT_PROVIDER_INVALID"
description: "The specified payment provider is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PAYMENT_PROVIDER_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified payment provider is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`payments.exportInvoice()`](/reference/telegram/functions/payments/export-invoice/)

## Python error class

```python
from miniproto.errors import PaymentProviderInvalid
```

Public access: `miniproto.errors.PaymentProviderInvalid`.

[Schema sources](/reference/telegram/#provenance)
