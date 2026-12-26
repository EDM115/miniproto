---
title: "EMAIL_NOT_SETUP"
description: "In order to change the login email with emailVerifyPurposeLoginChange, an existing login email must already be set using emailVerifyPurposeLoginSetup."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:EMAIL_NOT_SETUP"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

In order to change the login email with emailVerifyPurposeLoginChange, an existing login email must already be set using emailVerifyPurposeLoginSetup.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.sendVerifyEmailCode()`](/reference/telegram/functions/account/send-verify-email-code/)

## Python error class

```python
from miniproto.errors import EmailNotSetup
```

Public access: `miniproto.errors.EmailNotSetup`.

[Schema sources](/reference/telegram/#provenance)
