---
title: "INPUT_STARS_NANOS_INVALID"
description: "The specified offer amount in nanotons is invalid, see [here &raquo;](https://core.telegram.org/api/gifts#collectible-gift-purchase-offers) for the allowed range."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:INPUT_STARS_NANOS_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified offer amount in nanotons is invalid, see [here &raquo;](https://core.telegram.org/api/gifts#collectible-gift-purchase-offers) for the allowed range.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.sendStarGiftOffer()`](/reference/telegram/functions/payments/send-star-gift-offer/)

## Python error class

```python
from miniproto.errors import InputStarsNanosInvalid
```

Public access: `miniproto.errors.InputStarsNanosInvalid`.

[Schema sources](/reference/telegram/#provenance)
