---
title: "inputPaymentCredentialsApplePay"
description: "Telegram type inputPaymentCredentialsApplePay returning InputPaymentCredentials."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputPaymentCredentialsApplePay"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x0aa1c39f"
---

## Signature

```tl
inputPaymentCredentialsApplePay#0aa1c39f payment_data:DataJSON = InputPaymentCredentials;
```

## Result type

`InputPaymentCredentials`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| payment_data | DataJSON | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputPaymentCredentialsApplePay
```

Public access: `miniproto.raw.types.InputPaymentCredentialsApplePay`.

## Result family

[`InputPaymentCredentials`](/reference/telegram/types/results/input-payment-credentials/)

## Relationships

- Result family: [`InputPaymentCredentials`](/reference/telegram/types/results/input-payment-credentials/)
- Related constructors: [`inputPaymentCredentials`](/reference/telegram/types/base/input-payment-credentials/), [`inputPaymentCredentialsGooglePay`](/reference/telegram/types/base/input-payment-credentials-google-pay/), [`inputPaymentCredentialsSaved`](/reference/telegram/types/base/input-payment-credentials-saved/)
- Accepted by: [`payments.sendPaymentForm()`](/reference/telegram/functions/payments/send-payment-form/)

[Schema sources](/reference/telegram/#provenance)
