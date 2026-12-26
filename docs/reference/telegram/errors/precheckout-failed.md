---
title: "PRECHECKOUT_FAILED"
description: "Precheckout failed, a detailed and localized description for the error will be emitted via an [updateServiceNotification as specified here &raquo;](https://core.telegram.org/api/errors#406-not-acceptable)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:PRECHECKOUT_FAILED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Precheckout failed, a detailed and localized description for the error will be emitted via an [updateServiceNotification as specified here &raquo;](https://core.telegram.org/api/errors#406-not-acceptable).

## Error details

- code: 406
- parameterized: no
- mapped methods: [`payments.sendStarsForm()`](/reference/telegram/functions/payments/send-stars-form/)

## Python error class

```python
from miniproto.errors import PrecheckoutFailed
```

Public access: `miniproto.errors.PrecheckoutFailed`.

[Schema sources](/reference/telegram/#provenance)
