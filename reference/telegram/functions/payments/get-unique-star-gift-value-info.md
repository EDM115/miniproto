# payments.getUniqueStarGiftValueInfo()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-unique-star-gift-value-info/

## Signature

```tl
payments.getUniqueStarGiftValueInfo#4365af6b slug:string = payments.UniqueStarGiftValueInfo;
```

## Result type

`payments.UniqueStarGiftValueInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| slug | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import PaymentsGetUniqueStarGiftValueInfo
```

Public access: `miniproto.raw.functions.PaymentsGetUniqueStarGiftValueInfo`.

## Result family

[`payments.UniqueStarGiftValueInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-unique-star-gift-value-info.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`STARGIFT_SLUG_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-slug-invalid.md) | The specified gift slug is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`payments.UniqueStarGiftValueInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-unique-star-gift-value-info.md)
Known selected constructors: [`payments.uniqueStarGiftValueInfo`](https://edm115.github.io/miniproto/reference/telegram/types/payments/unique-star-gift-value-info.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
