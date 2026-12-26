---
title: "GIFT_SLUG_EXPIRED"
description: "The specified gift slug has expired."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:GIFT_SLUG_EXPIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified gift slug has expired.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.applyGiftCode()`](/reference/telegram/functions/payments/apply-gift-code/), [`payments.checkGiftCode()`](/reference/telegram/functions/payments/check-gift-code/)

## Python error class

```python
from miniproto.errors import GiftSlugExpired
```

Public access: `miniproto.errors.GiftSlugExpired`.

[Schema sources](/reference/telegram/#provenance)
