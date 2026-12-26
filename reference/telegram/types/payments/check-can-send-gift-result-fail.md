# payments.checkCanSendGiftResultFail

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/check-can-send-gift-result-fail/

## Signature

```tl
payments.checkCanSendGiftResultFail#d5e58274 reason:TextWithEntities = payments.CheckCanSendGiftResult;
```

## Result type

`payments.CheckCanSendGiftResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| reason | TextWithEntities | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentsCheckCanSendGiftResultFail
```

Public access: `miniproto.raw.types.PaymentsCheckCanSendGiftResultFail`.

## Result family

[`payments.CheckCanSendGiftResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-check-can-send-gift-result.md)

## Relationships

- Result family: [`payments.CheckCanSendGiftResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-check-can-send-gift-result.md)
- Related constructors: [`payments.checkCanSendGiftResultOk`](https://edm115.github.io/miniproto/reference/telegram/types/payments/check-can-send-gift-result-ok.md)
- Returned by: [`payments.checkCanSendGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/check-can-send-gift.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
