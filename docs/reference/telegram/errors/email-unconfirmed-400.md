---
title: "EMAIL_UNCONFIRMED_%d"
description: "The provided email isn't confirmed, %d is the length of the verification code that was just sent to the email: use [account.verifyEmail](https://core.telegram.org/method/account.verifyEmail) to enter the received verification code and enable the recovery email."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:EMAIL_UNCONFIRMED_%d"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided email isn't confirmed, %d is the length of the verification code that was just sent to the email: use [account.verifyEmail](https://core.telegram.org/method/account.verifyEmail) to enter the received verification code and enable the recovery email.

## Error details

- code: 400
- parameterized: yes
- mapped methods: [`account.updatePasswordSettings()`](/reference/telegram/functions/account/update-password-settings/)

## Python error class

```python
from miniproto.errors import EmailUnconfirmedValue
```

Public access: `miniproto.errors.EmailUnconfirmedValue`.

[Schema sources](/reference/telegram/#provenance)
