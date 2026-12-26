# payments.validatedRequestedInfo

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/validated-requested-info/

## Signature

```tl
payments.validatedRequestedInfo#d1451883 flags:# id:flags.0?string shipping_options:flags.1?Vector<ShippingOption> = payments.ValidatedRequestedInfo;
```

## Result type

`payments.ValidatedRequestedInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| id | flags.0?string | flags.0 | — |  |
| shipping_options | flags.1?Vector<ShippingOption> | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| id | 0 | Controlled by `flags`; present when this bit is set. |
| shipping_options | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsValidatedRequestedInfo
```

Public access: `miniproto.raw.types.PaymentsValidatedRequestedInfo`.

## Result family

[`payments.ValidatedRequestedInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-validated-requested-info.md)

## Relationships

- Result family: [`payments.ValidatedRequestedInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-validated-requested-info.md)
- Returned by: [`payments.validateRequestedInfo()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/validate-requested-info.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
