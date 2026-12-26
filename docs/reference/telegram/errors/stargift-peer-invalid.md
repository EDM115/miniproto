---
title: "STARGIFT_PEER_INVALID"
description: "The specified inputSavedStarGiftChat.peer is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STARGIFT_PEER_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified inputSavedStarGiftChat.peer is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.convertStarGift()`](/reference/telegram/functions/payments/convert-star-gift/), [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/), [`payments.transferStarGift()`](/reference/telegram/functions/payments/transfer-star-gift/)

## Python error class

```python
from miniproto.errors import StargiftPeerInvalid
```

Public access: `miniproto.errors.StargiftPeerInvalid`.

[Schema sources](/reference/telegram/#provenance)
