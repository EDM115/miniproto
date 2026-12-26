# payments.bankCardData

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/bank-card-data/

## Signature

```tl
payments.bankCardData#3e24e573 title:string open_urls:Vector<BankCardOpenUrl> = payments.BankCardData;
```

## Result type

`payments.BankCardData`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| title | string | — | — |  |
| open_urls | Vector<BankCardOpenUrl> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentsBankCardData
```

Public access: `miniproto.raw.types.PaymentsBankCardData`.

## Result family

[`payments.BankCardData`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-bank-card-data.md)

## Relationships

- Result family: [`payments.BankCardData`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-bank-card-data.md)
- Returned by: [`payments.getBankCardData()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-bank-card-data.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
