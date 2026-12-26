---
title: "WEBDOCUMENT_MIME_INVALID"
description: "Invalid webdocument mime type provided."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:WEBDOCUMENT_MIME_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Invalid webdocument mime type provided.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/), [`payments.exportInvoice()`](/reference/telegram/functions/payments/export-invoice/)

## Python error class

```python
from miniproto.errors import WebdocumentMimeInvalid
```

Public access: `miniproto.errors.WebdocumentMimeInvalid`.

[Schema sources](/reference/telegram/#provenance)
