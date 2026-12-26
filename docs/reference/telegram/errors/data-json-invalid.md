---
title: "DATA_JSON_INVALID"
description: "The provided JSON data is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:DATA_JSON_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided JSON data is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`bots.answerWebhookJSONQuery()`](/reference/telegram/functions/bots/answer-webhook-jsonquery/), [`bots.invokeWebViewCustomMethod()`](/reference/telegram/functions/bots/invoke-web-view-custom-method/), [`bots.sendCustomRequest()`](/reference/telegram/functions/bots/send-custom-request/), [`help.acceptTermsOfService()`](/reference/telegram/functions/help/accept-terms-of-service/), [`payments.assignPlayMarketTransaction()`](/reference/telegram/functions/payments/assign-play-market-transaction/), [`phone.joinGroupCall()`](/reference/telegram/functions/phone/join-group-call/), [`phone.saveCallDebug()`](/reference/telegram/functions/phone/save-call-debug/)

## Python error class

```python
from miniproto.errors import DataJsonInvalid
```

Public access: `miniproto.errors.DataJsonInvalid`.

[Schema sources](/reference/telegram/#provenance)
