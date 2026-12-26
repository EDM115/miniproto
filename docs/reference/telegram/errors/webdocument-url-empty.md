---
title: "WEBDOCUMENT_URL_EMPTY"
description: "The passed web document URL is empty."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:WEBDOCUMENT_URL_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The passed web document URL is empty.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/), [`payments.exportInvoice()`](/reference/telegram/functions/payments/export-invoice/)

## Python error class

```python
from miniproto.errors import WebdocumentUrlEmpty
```

Public access: `miniproto.errors.WebdocumentUrlEmpty`.

[Schema sources](/reference/telegram/#provenance)
