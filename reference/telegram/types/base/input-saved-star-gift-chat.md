# inputSavedStarGiftChat

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-saved-star-gift-chat/

## Signature

```tl
inputSavedStarGiftChat#f101aa7f peer:InputPeer saved_id:long = InputSavedStarGift;
```

## Result type

`InputSavedStarGift`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | InputPeer | — | — |  |
| saved_id | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputSavedStarGiftChat
```

Public access: `miniproto.raw.types.InputSavedStarGiftChat`.

## Result family

[`InputSavedStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-saved-star-gift.md)

## Relationships

- Result family: [`InputSavedStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-saved-star-gift.md)
- Related constructors: [`inputSavedStarGiftSlug`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-saved-star-gift-slug.md), [`inputSavedStarGiftUser`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-saved-star-gift-user.md)
- Accepted by: [`payments.convertStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/convert-star-gift.md), [`payments.craftStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/craft-star-gift.md), [`payments.createStarGiftCollection()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/create-star-gift-collection.md), [`payments.deleteStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/delete-star-gift.md), [`payments.getSavedStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-saved-star-gift.md), [`payments.getStarGiftWithdrawalUrl()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-star-gift-withdrawal-url.md), [`payments.saveStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/save-star-gift.md), [`payments.toggleStarGiftsPinnedToTop()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/toggle-star-gifts-pinned-to-top.md), [`payments.transferStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/transfer-star-gift.md), [`payments.updateStarGiftCollection()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/update-star-gift-collection.md), [`payments.updateStarGiftPrice()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/update-star-gift-price.md), [`payments.upgradeStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/upgrade-star-gift.md), [`payments.withdrawStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/withdraw-star-gift.md), [`inputInvoiceStarGiftDropOriginalDetails`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-drop-original-details.md), [`inputInvoiceStarGiftTransfer`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-transfer.md), [`inputInvoiceStarGiftUpgrade`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-upgrade.md), [`inputShareThemeGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-share-theme-gift.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
