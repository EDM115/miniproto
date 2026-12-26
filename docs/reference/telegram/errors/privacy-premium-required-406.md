---
title: "PRIVACY_PREMIUM_REQUIRED"
description: "You need a [Telegram Premium subscription](https://core.telegram.org/api/premium) to send a message to this user."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:PRIVACY_PREMIUM_REQUIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You need a [Telegram Premium subscription](https://core.telegram.org/api/premium) to send a message to this user.

## Error details

- code: 406
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/)

## Python error class

```python
from miniproto.errors import PrivacyPremiumRequired406
```

Public access: `miniproto.errors.PrivacyPremiumRequired406`.

[Schema sources](/reference/telegram/#provenance)
