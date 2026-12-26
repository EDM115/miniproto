---
title: "BOT_PAYMENTS_DISABLED"
description: "Please enable bot payments in botfather before calling this method."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BOT_PAYMENTS_DISABLED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Please enable bot payments in botfather before calling this method.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/)

## Python error class

```python
from miniproto.errors import BotPaymentsDisabled
```

Public access: `miniproto.errors.BotPaymentsDisabled`.

[Schema sources](/reference/telegram/#provenance)
