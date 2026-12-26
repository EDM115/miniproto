---
title: "payments.getBankCardData"
description: "Telegram function payments.getBankCardData() returning payments.BankCardData."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "payments.getBankCardData"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x2e79d779"
---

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

[`payments.BankCardData`](/reference/telegram/types/results/payments-bank-card-data/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BANK_CARD_NUMBER_INVALID`](/reference/telegram/errors/bank-card-number-invalid/) | The specified card number is invalid. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`payments.BankCardData`](/reference/telegram/types/results/payments-bank-card-data/)
Known selected constructors: [`payments.bankCardData`](/reference/telegram/types/payments/bank-card-data/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
