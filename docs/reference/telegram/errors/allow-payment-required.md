---
title: "ALLOW_PAYMENT_REQUIRED"
description: "This peer only accepts [paid messages &raquo;](https://core.telegram.org/api/paid-messages): this error is only emitted for older layers without paid messages support, so the client must be updated in order to use paid messages.  ."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:ALLOW_PAYMENT_REQUIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

This peer only accepts [paid messages &raquo;](https://core.telegram.org/api/paid-messages): this error is only emitted for older layers without paid messages support, so the client must be updated in order to use paid messages.  .

## Error details

- code: 406
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/)

## Python error class

```python
from miniproto.errors import AllowPaymentRequired
```

Public access: `miniproto.errors.AllowPaymentRequired`.

[Schema sources](/reference/telegram/#provenance)
