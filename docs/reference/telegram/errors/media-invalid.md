---
title: "MEDIA_INVALID"
description: "Media invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MEDIA_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Media invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMultiMedia()`](/reference/telegram/functions/messages/send-multi-media/), [`messages.uploadImportedMedia()`](/reference/telegram/functions/messages/upload-imported-media/), [`messages.uploadMedia()`](/reference/telegram/functions/messages/upload-media/), [`payments.exportInvoice()`](/reference/telegram/functions/payments/export-invoice/)

## Python error class

```python
from miniproto.errors import MediaInvalid
```

Public access: `miniproto.errors.MediaInvalid`.

[Schema sources](/reference/telegram/#provenance)
