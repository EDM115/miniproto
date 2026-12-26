---
title: "QUERY_ID_INVALID"
description: "The query ID is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:QUERY_ID_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The query ID is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`bots.answerWebhookJSONQuery()`](/reference/telegram/functions/bots/answer-webhook-jsonquery/), [`messages.sendWebViewResultMessage()`](/reference/telegram/functions/messages/send-web-view-result-message/), [`messages.setBotCallbackAnswer()`](/reference/telegram/functions/messages/set-bot-callback-answer/), [`messages.setBotShippingResults()`](/reference/telegram/functions/messages/set-bot-shipping-results/), [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/)

## Python error class

```python
from miniproto.errors import QueryIdInvalid
```

Public access: `miniproto.errors.QueryIdInvalid`.

[Schema sources](/reference/telegram/#provenance)
