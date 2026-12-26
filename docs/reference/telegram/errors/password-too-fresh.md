---
title: "PASSWORD_TOO_FRESH_%d"
description: "The password was modified less than 24 hours ago, try again in %d seconds."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PASSWORD_TOO_FRESH_%d"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The password was modified less than 24 hours ago, try again in %d seconds.

## Error details

- code: 400
- parameterized: yes
- mapped methods: `channels.editCreator` (unavailable in this API snapshot), [`messages.editChatCreator()`](/reference/telegram/functions/messages/edit-chat-creator/), [`payments.getStarGiftWithdrawalUrl()`](/reference/telegram/functions/payments/get-star-gift-withdrawal-url/), [`payments.getStarsRevenueWithdrawalUrl()`](/reference/telegram/functions/payments/get-stars-revenue-withdrawal-url/), `stats.getBroadcastRevenueWithdrawalUrl` (unavailable in this API snapshot)

## Python error class

```python
from miniproto.errors import PasswordTooFresh
```

Public access: `miniproto.errors.PasswordTooFresh`.

[Schema sources](/reference/telegram/#provenance)
