---
title: "payments.checkCanSendGift"
description: "Telegram function payments.checkCanSendGift() returning payments.CheckCanSendGiftResult."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "payments.checkCanSendGift"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0xc0c4edc9"
---

## Signature

```tl
payments.checkCanSendGift#c0c4edc9 gift_id:long = payments.CheckCanSendGiftResult;
```

## Result type

`payments.CheckCanSendGiftResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| gift_id | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import PaymentsCheckCanSendGift
```

Public access: `miniproto.raw.functions.PaymentsCheckCanSendGift`.

## Result family

[`payments.CheckCanSendGiftResult`](/reference/telegram/types/results/payments-check-can-send-gift-result/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`STARGIFT_INVALID`](/reference/telegram/errors/stargift-invalid/) | The passed gift is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`payments.CheckCanSendGiftResult`](/reference/telegram/types/results/payments-check-can-send-gift-result/)
Known selected constructors: [`payments.checkCanSendGiftResultFail`](/reference/telegram/types/payments/check-can-send-gift-result-fail/), [`payments.checkCanSendGiftResultOk`](/reference/telegram/types/payments/check-can-send-gift-result-ok/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
