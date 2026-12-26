---
title: "USER_DISALLOWED_STARGIFTS"
description: "The recipient user has configured restrictions on which categories of star gifts they're willing to accept (unique, limited, or unlimited): the sender attempted to get a payment form for a gift that falls into a category the recipient has blocked."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:USER_DISALLOWED_STARGIFTS"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The recipient user has configured restrictions on which categories of star gifts they're willing to accept (unique, limited, or unlimited): the sender attempted to get a payment form for a gift that falls into a category the recipient has blocked.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/)

## Python error class

```python
from miniproto.errors import UserDisallowedStargifts
```

Public access: `miniproto.errors.UserDisallowedStargifts`.

[Schema sources](/reference/telegram/#provenance)
