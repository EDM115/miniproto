---
title: "SUBSCRIPTION_ID_INVALID"
description: "The specified subscription_id is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:SUBSCRIPTION_ID_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified subscription_id is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.getStarsTransactions()`](/reference/telegram/functions/payments/get-stars-transactions/)

## Python error class

```python
from miniproto.errors import SubscriptionIdInvalid
```

Public access: `miniproto.errors.SubscriptionIdInvalid`.

[Schema sources](/reference/telegram/#provenance)
