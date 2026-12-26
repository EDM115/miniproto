---
title: "payments.checkGiftCode"
description: "Telegram function payments.checkGiftCode() returning payments.CheckedGiftCode."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "payments.checkGiftCode"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x8e51b4c1"
---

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

[`payments.CheckedGiftCode`](/reference/telegram/types/results/payments-checked-gift-code/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`GIFT_SLUG_EXPIRED`](/reference/telegram/errors/gift-slug-expired/) | The specified gift slug has expired. |
| 400 | [`GIFT_SLUG_INVALID`](/reference/telegram/errors/gift-slug-invalid/) | The specified slug is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`payments.CheckedGiftCode`](/reference/telegram/types/results/payments-checked-gift-code/)
Known selected constructors: [`payments.checkedGiftCode`](/reference/telegram/types/payments/checked-gift-code/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
