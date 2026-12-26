---
title: "payments.getStarGiftAuctionState"
description: "Telegram function payments.getStarGiftAuctionState() returning payments.StarGiftAuctionState."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "payments.getStarGiftAuctionState"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x5c9ff4d6"
---

## Signature

```tl
payments.getStarGiftAuctionState#5c9ff4d6 auction:InputStarGiftAuction version:int = payments.StarGiftAuctionState;
```

## Result type

`payments.StarGiftAuctionState`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| auction | InputStarGiftAuction | — | — |  |
| version | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import PaymentsGetStarGiftAuctionState
```

Public access: `miniproto.raw.functions.PaymentsGetStarGiftAuctionState`.

## Result family

[`payments.StarGiftAuctionState`](/reference/telegram/types/results/payments-star-gift-auction-state/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`STARGIFT_INVALID`](/reference/telegram/errors/stargift-invalid/) | The passed gift is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputStarGiftAuction`](/reference/telegram/types/results/input-star-gift-auction/)
Known selected constructors: [`inputStarGiftAuction`](/reference/telegram/types/base/input-star-gift-auction/), [`inputStarGiftAuctionSlug`](/reference/telegram/types/base/input-star-gift-auction-slug/)

## Returned types

[`payments.StarGiftAuctionState`](/reference/telegram/types/results/payments-star-gift-auction-state/)
Known selected constructors: [`payments.starGiftAuctionState`](/reference/telegram/types/payments/star-gift-auction-state/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
