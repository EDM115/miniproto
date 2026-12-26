# payments.checkGiftCode()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/payments/check-gift-code/

## Signature

```tl
payments.checkGiftCode#8e51b4c1 slug:string = payments.CheckedGiftCode;
```

## Result type

`payments.CheckedGiftCode`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| slug | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import PaymentsCheckGiftCode
```

Public access: `miniproto.raw.functions.PaymentsCheckGiftCode`.

## Result family

[`payments.CheckedGiftCode`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-checked-gift-code.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`GIFT_SLUG_EXPIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/gift-slug-expired.md) | The specified gift slug has expired. |
| 400 | [`GIFT_SLUG_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/gift-slug-invalid.md) | The specified slug is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`payments.CheckedGiftCode`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-checked-gift-code.md)
Known selected constructors: [`payments.checkedGiftCode`](https://edm115.github.io/miniproto/reference/telegram/types/payments/checked-gift-code.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
