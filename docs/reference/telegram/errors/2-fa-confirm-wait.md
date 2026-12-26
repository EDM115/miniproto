---
title: "2FA_CONFIRM_WAIT_%d"
description: "Since this account is active and protected by a 2FA password, we will delete it in 1 week for security purposes. You can cancel this process at any time, you'll be able to reset your account in %d seconds."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "420:2FA_CONFIRM_WAIT_%d"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Since this account is active and protected by a 2FA password, we will delete it in 1 week for security purposes. You can cancel this process at any time, you'll be able to reset your account in %d seconds.

## Error details

- code: 420
- parameterized: yes
- mapped methods: [`account.deleteAccount()`](/reference/telegram/functions/account/delete-account/)

## Python error class

```python
from miniproto.errors import TwoFaConfirmWait
```

Public access: `miniproto.errors.TwoFaConfirmWait`.

[Schema sources](/reference/telegram/#provenance)
