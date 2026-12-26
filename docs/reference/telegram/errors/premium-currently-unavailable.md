---
title: "PREMIUM_CURRENTLY_UNAVAILABLE"
description: "You cannot currently purchase a Premium subscription."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:PREMIUM_CURRENTLY_UNAVAILABLE"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You cannot currently purchase a Premium subscription.

## Error details

- code: 406
- parameterized: no
- mapped methods: `payments.canPurchasePremium` (unavailable in this API snapshot), [`payments.canPurchaseStore()`](/reference/telegram/functions/payments/can-purchase-store/)

## Python error class

```python
from miniproto.errors import PremiumCurrentlyUnavailable
```

Public access: `miniproto.errors.PremiumCurrentlyUnavailable`.

[Schema sources](/reference/telegram/#provenance)
