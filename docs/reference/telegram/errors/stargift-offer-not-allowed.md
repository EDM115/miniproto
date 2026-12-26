---
title: "STARGIFT_OFFER_NOT_ALLOWED"
description: "You can't send a purchase offer for this gift."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STARGIFT_OFFER_NOT_ALLOWED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't send a purchase offer for this gift.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.sendStarGiftOffer()`](/reference/telegram/functions/payments/send-star-gift-offer/)

## Python error class

```python
from miniproto.errors import StargiftOfferNotAllowed
```

Public access: `miniproto.errors.StargiftOfferNotAllowed`.

[Schema sources](/reference/telegram/#provenance)
