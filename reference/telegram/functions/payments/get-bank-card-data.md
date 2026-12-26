# payments.getBankCardData()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-bank-card-data/

## Signature

```tl
payments.getBankCardData#2e79d779 number:string = payments.BankCardData;
```

## Result type

`payments.BankCardData`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| number | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import PaymentsGetBankCardData
```

Public access: `miniproto.raw.functions.PaymentsGetBankCardData`.

## Result family

[`payments.BankCardData`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-bank-card-data.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BANK_CARD_NUMBER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/bank-card-number-invalid.md) | The specified card number is invalid. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`payments.BankCardData`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-bank-card-data.md)
Known selected constructors: [`payments.bankCardData`](https://edm115.github.io/miniproto/reference/telegram/types/payments/bank-card-data.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
