---
title: "TMP_PASSWORD_INVALID"
description: "The passed tmp_password is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:TMP_PASSWORD_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The passed tmp_password is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.sendPaymentForm()`](/reference/telegram/functions/payments/send-payment-form/)

## Python error class

```python
from miniproto.errors import TmpPasswordInvalid
```

Public access: `miniproto.errors.TmpPasswordInvalid`.

[Schema sources](/reference/telegram/#provenance)
