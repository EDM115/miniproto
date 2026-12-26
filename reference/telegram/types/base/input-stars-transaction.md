# inputStarsTransaction

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-stars-transaction/

## Signature

```tl
inputStarsTransaction#206ae6d1 flags:# refund:flags.0?true id:string = InputStarsTransaction;
```

## Result type

`InputStarsTransaction`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| refund | flags.0?true | flags.0 | — |  |
| id | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| refund | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputStarsTransaction
```

Public access: `miniproto.raw.types.InputStarsTransaction`.

## Result family

[`InputStarsTransaction`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-stars-transaction.md)

## Relationships

- Result family: [`InputStarsTransaction`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-stars-transaction.md)
- Accepted by: [`payments.getStarsTransactionsByID()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-stars-transactions-by-id.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
