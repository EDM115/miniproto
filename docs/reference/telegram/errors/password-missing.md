---
title: "PASSWORD_MISSING"
description: "You must [enable 2FA](https://core.telegram.org/api/srp) before executing this operation."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PASSWORD_MISSING"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You must [enable 2FA](https://core.telegram.org/api/srp) before executing this operation.

## Error details

- code: 400
- parameterized: no
- mapped methods: `channels.editCreator` (unavailable in this API snapshot), [`messages.editChatCreator()`](/reference/telegram/functions/messages/edit-chat-creator/), [`messages.getBotCallbackAnswer()`](/reference/telegram/functions/messages/get-bot-callback-answer/), [`payments.getStarsRevenueWithdrawalUrl()`](/reference/telegram/functions/payments/get-stars-revenue-withdrawal-url/), `stats.getBroadcastRevenueWithdrawalUrl` (unavailable in this API snapshot)

## Python error class

```python
from miniproto.errors import PasswordMissing
```

Public access: `miniproto.errors.PasswordMissing`.

[Schema sources](/reference/telegram/#provenance)
