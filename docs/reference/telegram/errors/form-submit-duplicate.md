---
title: "FORM_SUBMIT_DUPLICATE"
description: "The same payment form was already submitted.  ."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:FORM_SUBMIT_DUPLICATE"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The same payment form was already submitted.  .

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.sendStarsForm()`](/reference/telegram/functions/payments/send-stars-form/)

## Python error class

```python
from miniproto.errors import FormSubmitDuplicate
```

Public access: `miniproto.errors.FormSubmitDuplicate`.

[Schema sources](/reference/telegram/#provenance)
