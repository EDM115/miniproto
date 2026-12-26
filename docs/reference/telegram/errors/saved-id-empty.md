---
title: "SAVED_ID_EMPTY"
description: "The passed inputSavedStarGiftChat.saved_id is empty."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:SAVED_ID_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The passed inputSavedStarGiftChat.saved_id is empty.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.convertStarGift()`](/reference/telegram/functions/payments/convert-star-gift/), [`payments.craftStarGift()`](/reference/telegram/functions/payments/craft-star-gift/), [`payments.getSavedStarGift()`](/reference/telegram/functions/payments/get-saved-star-gift/), [`payments.saveStarGift()`](/reference/telegram/functions/payments/save-star-gift/), [`payments.transferStarGift()`](/reference/telegram/functions/payments/transfer-star-gift/), [`payments.updateStarGiftPrice()`](/reference/telegram/functions/payments/update-star-gift-price/), [`payments.upgradeStarGift()`](/reference/telegram/functions/payments/upgrade-star-gift/)

## Python error class

```python
from miniproto.errors import SavedIdEmpty
```

Public access: `miniproto.errors.SavedIdEmpty`.

[Schema sources](/reference/telegram/#provenance)
