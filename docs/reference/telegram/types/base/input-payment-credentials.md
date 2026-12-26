---
title: "inputPaymentCredentials"
description: "Telegram type inputPaymentCredentials returning InputPaymentCredentials."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputPaymentCredentials"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3417d728"
---

## Signature

```tl
inputPaymentCredentials#3417d728 flags:# save:flags.0?true data:DataJSON = InputPaymentCredentials;
```

## Result type

`InputPaymentCredentials`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| save | flags.0?true | flags.0 | — |  |
| data | DataJSON | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| save | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputPaymentCredentials
```

Public access: `miniproto.raw.types.InputPaymentCredentials`.

## Result family

[`InputPaymentCredentials`](/reference/telegram/types/results/input-payment-credentials/)

## Relationships

- Result family: [`InputPaymentCredentials`](/reference/telegram/types/results/input-payment-credentials/)
- Related constructors: [`inputPaymentCredentialsApplePay`](/reference/telegram/types/base/input-payment-credentials-apple-pay/), [`inputPaymentCredentialsGooglePay`](/reference/telegram/types/base/input-payment-credentials-google-pay/), [`inputPaymentCredentialsSaved`](/reference/telegram/types/base/input-payment-credentials-saved/)
- Accepted by: [`payments.sendPaymentForm()`](/reference/telegram/functions/payments/send-payment-form/)

[Schema sources](/reference/telegram/#provenance)
