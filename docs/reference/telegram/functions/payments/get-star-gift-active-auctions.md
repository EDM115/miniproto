---
title: "payments.getStarGiftActiveAuctions"
description: "Telegram function payments.getStarGiftActiveAuctions() returning payments.StarGiftActiveAuctions."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "payments.getStarGiftActiveAuctions"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa5d0514d"
---

## Signature

```tl
payments.getStarGiftActiveAuctions#a5d0514d hash:long = payments.StarGiftActiveAuctions;
```

## Result type

`payments.StarGiftActiveAuctions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import PaymentsGetStarGiftActiveAuctions
```

Public access: `miniproto.raw.functions.PaymentsGetStarGiftActiveAuctions`.

## Result family

[`payments.StarGiftActiveAuctions`](/reference/telegram/types/results/payments-star-gift-active-auctions/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`payments.StarGiftActiveAuctions`](/reference/telegram/types/results/payments-star-gift-active-auctions/)
Known selected constructors: [`payments.starGiftActiveAuctions`](/reference/telegram/types/payments/star-gift-active-auctions/), [`payments.starGiftActiveAuctionsNotModified`](/reference/telegram/types/payments/star-gift-active-auctions-not-modified/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
