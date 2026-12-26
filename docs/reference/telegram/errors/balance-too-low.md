---
title: "BALANCE_TOO_LOW"
description: "The transaction cannot be completed because the current [Telegram Stars balance](https://core.telegram.org/api/stars) is too low."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BALANCE_TOO_LOW"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The transaction cannot be completed because the current [Telegram Stars balance](https://core.telegram.org/api/stars) is too low.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.sendPaidReaction()`](/reference/telegram/functions/messages/send-paid-reaction/), [`payments.sendStarsForm()`](/reference/telegram/functions/payments/send-stars-form/)

## Python error class

```python
from miniproto.errors import BalanceTooLow
```

Public access: `miniproto.errors.BalanceTooLow`.

[Schema sources](/reference/telegram/#provenance)
