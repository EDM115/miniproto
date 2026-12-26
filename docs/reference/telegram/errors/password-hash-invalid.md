---
title: "PASSWORD_HASH_INVALID"
description: "The provided password hash is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PASSWORD_HASH_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided password hash is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: `account.checkPassword` (unavailable in this API snapshot), [`account.deleteAccount()`](/reference/telegram/functions/account/delete-account/), [`account.getPasswordSettings()`](/reference/telegram/functions/account/get-password-settings/), [`account.getTmpPassword()`](/reference/telegram/functions/account/get-tmp-password/), [`account.updatePasswordSettings()`](/reference/telegram/functions/account/update-password-settings/), [`auth.checkPassword()`](/reference/telegram/functions/auth/check-password/), `channels.editCreator` (unavailable in this API snapshot), [`messages.editChatCreator()`](/reference/telegram/functions/messages/edit-chat-creator/), [`payments.getStarGiftWithdrawalUrl()`](/reference/telegram/functions/payments/get-star-gift-withdrawal-url/), [`payments.getStarsRevenueWithdrawalUrl()`](/reference/telegram/functions/payments/get-stars-revenue-withdrawal-url/), `stats.getBroadcastRevenueWithdrawalUrl` (unavailable in this API snapshot)

## Python error class

```python
from miniproto.errors import PasswordHashInvalid
```

Public access: `miniproto.errors.PasswordHashInvalid`.

[Schema sources](/reference/telegram/#provenance)
