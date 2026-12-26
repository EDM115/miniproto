---
title: "inputPaymentCredentialsGooglePay"
description: "Telegram type inputPaymentCredentialsGooglePay returning InputPaymentCredentials."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputPaymentCredentialsGooglePay"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x8ac32801"
---

## Signature

```tl
inputPaymentCredentialsGooglePay#8ac32801 payment_token:DataJSON = InputPaymentCredentials;
```

## Result type

`InputPaymentCredentials`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| payment_token | DataJSON | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputPaymentCredentialsGooglePay
```

Public access: `miniproto.raw.types.InputPaymentCredentialsGooglePay`.

## Result family

[`InputPaymentCredentials`](/reference/telegram/types/results/input-payment-credentials/)

## Relationships

- Result family: [`InputPaymentCredentials`](/reference/telegram/types/results/input-payment-credentials/)
- Related constructors: [`inputPaymentCredentials`](/reference/telegram/types/base/input-payment-credentials/), [`inputPaymentCredentialsApplePay`](/reference/telegram/types/base/input-payment-credentials-apple-pay/), [`inputPaymentCredentialsSaved`](/reference/telegram/types/base/input-payment-credentials-saved/)
- Accepted by: [`payments.sendPaymentForm()`](/reference/telegram/functions/payments/send-payment-form/)

[Schema sources](/reference/telegram/#provenance)
