---
title: "STARS_PAYMENT_REQUIRED"
description: "To import this chat invite link, you must first [pay for the associated Telegram Star subscription &raquo;](https://core.telegram.org/api/subscriptions#channel-subscriptions)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STARS_PAYMENT_REQUIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

To import this chat invite link, you must first [pay for the associated Telegram Star subscription &raquo;](https://core.telegram.org/api/subscriptions#channel-subscriptions).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.importChatInvite()`](/reference/telegram/functions/messages/import-chat-invite/)

## Python error class

```python
from miniproto.errors import StarsPaymentRequired
```

Public access: `miniproto.errors.StarsPaymentRequired`.

[Schema sources](/reference/telegram/#provenance)
