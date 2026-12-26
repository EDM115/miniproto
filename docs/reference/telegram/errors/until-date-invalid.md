---
title: "UNTIL_DATE_INVALID"
description: "Invalid until date provided."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:UNTIL_DATE_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Invalid until date provided.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editChatDefaultBannedRights()`](/reference/telegram/functions/messages/edit-chat-default-banned-rights/), [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/)

## Python error class

```python
from miniproto.errors import UntilDateInvalid
```

Public access: `miniproto.errors.UntilDateInvalid`.

[Schema sources](/reference/telegram/#provenance)
