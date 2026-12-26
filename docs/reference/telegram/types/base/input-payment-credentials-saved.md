---
title: "inputPaymentCredentialsSaved"
description: "Telegram type inputPaymentCredentialsSaved returning InputPaymentCredentials."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputPaymentCredentialsSaved"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xc10eb2cf"
---

## Signature

```tl
inputPaymentCredentialsSaved#c10eb2cf id:string tmp_password:bytes = InputPaymentCredentials;
```

## Result type

`InputPaymentCredentials`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | string | — | — |  |
| tmp_password | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputPaymentCredentialsSaved
```

Public access: `miniproto.raw.types.InputPaymentCredentialsSaved`.

## Result family

[`InputPaymentCredentials`](/reference/telegram/types/results/input-payment-credentials/)

## Relationships

- Result family: [`InputPaymentCredentials`](/reference/telegram/types/results/input-payment-credentials/)
- Related constructors: [`inputPaymentCredentials`](/reference/telegram/types/base/input-payment-credentials/), [`inputPaymentCredentialsApplePay`](/reference/telegram/types/base/input-payment-credentials-apple-pay/), [`inputPaymentCredentialsGooglePay`](/reference/telegram/types/base/input-payment-credentials-google-pay/)
- Accepted by: [`payments.sendPaymentForm()`](/reference/telegram/functions/payments/send-payment-form/)

[Schema sources](/reference/telegram/#provenance)
