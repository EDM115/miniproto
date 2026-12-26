---
title: "WEBPAGE_CURL_FAILED"
description: "Failure while fetching the webpage with cURL."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:WEBPAGE_CURL_FAILED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Failure while fetching the webpage with cURL.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendInlineBotResult()`](/reference/telegram/functions/messages/send-inline-bot-result/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.uploadMedia()`](/reference/telegram/functions/messages/upload-media/)

## Python error class

```python
from miniproto.errors import WebpageCurlFailed
```

Public access: `miniproto.errors.WebpageCurlFailed`.

[Schema sources](/reference/telegram/#provenance)
