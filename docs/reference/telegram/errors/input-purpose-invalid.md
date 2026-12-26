---
title: "INPUT_PURPOSE_INVALID"
description: "The specified payment purpose is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:INPUT_PURPOSE_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified payment purpose is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.assignAppStoreTransaction()`](/reference/telegram/functions/payments/assign-app-store-transaction/), [`payments.canPurchaseStore()`](/reference/telegram/functions/payments/can-purchase-store/)

## Python error class

```python
from miniproto.errors import InputPurposeInvalid
```

Public access: `miniproto.errors.InputPurposeInvalid`.

[Schema sources](/reference/telegram/#provenance)
