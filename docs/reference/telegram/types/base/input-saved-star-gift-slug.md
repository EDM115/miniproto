---
title: "inputSavedStarGiftSlug"
description: "Telegram type inputSavedStarGiftSlug returning InputSavedStarGift."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputSavedStarGiftSlug"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x2085c238"
---

## Signature

```tl
inputSavedStarGiftSlug#2085c238 slug:string = InputSavedStarGift;
```

## Result type

`InputSavedStarGift`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| slug | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputSavedStarGiftSlug
```

Public access: `miniproto.raw.types.InputSavedStarGiftSlug`.

## Result family

[`InputSavedStarGift`](/reference/telegram/types/results/input-saved-star-gift/)

## Relationships

- Result family: [`InputSavedStarGift`](/reference/telegram/types/results/input-saved-star-gift/)
- Related constructors: [`inputSavedStarGiftChat`](/reference/telegram/types/base/input-saved-star-gift-chat/), [`inputSavedStarGiftUser`](/reference/telegram/types/base/input-saved-star-gift-user/)
- Accepted by: [`payments.convertStarGift()`](/reference/telegram/functions/payments/convert-star-gift/), [`payments.craftStarGift()`](/reference/telegram/functions/payments/craft-star-gift/), [`payments.createStarGiftCollection()`](/reference/telegram/functions/payments/create-star-gift-collection/), [`payments.deleteStarGift()`](/reference/telegram/functions/payments/delete-star-gift/), [`payments.getSavedStarGift()`](/reference/telegram/functions/payments/get-saved-star-gift/), [`payments.getStarGiftWithdrawalUrl()`](/reference/telegram/functions/payments/get-star-gift-withdrawal-url/), [`payments.saveStarGift()`](/reference/telegram/functions/payments/save-star-gift/), [`payments.toggleStarGiftsPinnedToTop()`](/reference/telegram/functions/payments/toggle-star-gifts-pinned-to-top/), [`payments.transferStarGift()`](/reference/telegram/functions/payments/transfer-star-gift/), [`payments.updateStarGiftCollection()`](/reference/telegram/functions/payments/update-star-gift-collection/), [`payments.updateStarGiftPrice()`](/reference/telegram/functions/payments/update-star-gift-price/), [`payments.upgradeStarGift()`](/reference/telegram/functions/payments/upgrade-star-gift/), [`payments.withdrawStarGift()`](/reference/telegram/functions/payments/withdraw-star-gift/), [`inputInvoiceStarGiftDropOriginalDetails`](/reference/telegram/types/base/input-invoice-star-gift-drop-original-details/), [`inputInvoiceStarGiftTransfer`](/reference/telegram/types/base/input-invoice-star-gift-transfer/), [`inputInvoiceStarGiftUpgrade`](/reference/telegram/types/base/input-invoice-star-gift-upgrade/), [`inputShareThemeGift`](/reference/telegram/types/base/input-share-theme-gift/)

[Schema sources](/reference/telegram/#provenance)
