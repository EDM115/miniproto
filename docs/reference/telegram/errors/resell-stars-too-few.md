---
title: "RESELL_STARS_TOO_FEW"
description: "The offered price is too low."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:RESELL_STARS_TOO_FEW"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The offered price is too low.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.sendStarGiftOffer()`](/reference/telegram/functions/payments/send-star-gift-offer/)

## Python error class

```python
from miniproto.errors import ResellStarsTooFew
```

Public access: `miniproto.errors.ResellStarsTooFew`.

[Schema sources](/reference/telegram/#provenance)
