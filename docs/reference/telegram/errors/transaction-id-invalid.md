---
title: "TRANSACTION_ID_INVALID"
description: "The specified transaction ID is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:TRANSACTION_ID_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified transaction ID is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.getStarsTransactionsByID()`](/reference/telegram/functions/payments/get-stars-transactions-by-id/)

## Python error class

```python
from miniproto.errors import TransactionIdInvalid
```

Public access: `miniproto.errors.TransactionIdInvalid`.

[Schema sources](/reference/telegram/#provenance)
