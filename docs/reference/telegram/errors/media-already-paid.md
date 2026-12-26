---
title: "MEDIA_ALREADY_PAID"
description: "You already paid for the specified media."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MEDIA_ALREADY_PAID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You already paid for the specified media.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.sendStarsForm()`](/reference/telegram/functions/payments/send-stars-form/)

## Python error class

```python
from miniproto.errors import MediaAlreadyPaid
```

Public access: `miniproto.errors.MediaAlreadyPaid`.

[Schema sources](/reference/telegram/#provenance)
