# payments.savedInfo

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/saved-info/

## Signature

```tl
payments.savedInfo#fb8fe43c flags:# has_saved_credentials:flags.1?true saved_info:flags.0?PaymentRequestedInfo = payments.SavedInfo;
```

## Result type

`payments.SavedInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| has_saved_credentials | flags.1?true | flags.1 | — |  |
| saved_info | flags.0?PaymentRequestedInfo | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| has_saved_credentials | 1 | Controlled by `flags`; present when this bit is set. |
| saved_info | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsSavedInfo
```

Public access: `miniproto.raw.types.PaymentsSavedInfo`.

## Result family

[`payments.SavedInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-saved-info.md)

## Relationships

- Result family: [`payments.SavedInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-saved-info.md)
- Returned by: [`payments.getSavedInfo()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-saved-info.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
