---
title: "payments.getUniqueStarGiftValueInfo"
description: "Telegram function payments.getUniqueStarGiftValueInfo() returning payments.UniqueStarGiftValueInfo."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "payments.getUniqueStarGiftValueInfo"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4365af6b"
---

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

[`payments.UniqueStarGiftValueInfo`](/reference/telegram/types/results/payments-unique-star-gift-value-info/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`STARGIFT_SLUG_INVALID`](/reference/telegram/errors/stargift-slug-invalid/) | The specified gift slug is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`payments.UniqueStarGiftValueInfo`](/reference/telegram/types/results/payments-unique-star-gift-value-info/)
Known selected constructors: [`payments.uniqueStarGiftValueInfo`](/reference/telegram/types/payments/unique-star-gift-value-info/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
