---
title: "CREDENTIAL_INVALID"
description: "The specified credential is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CREDENTIAL_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified credential is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.registerPasskey()`](/reference/telegram/functions/account/register-passkey/), [`auth.finishPasskeyLogin()`](/reference/telegram/functions/auth/finish-passkey-login/)

## Python error class

```python
from miniproto.errors import CredentialInvalid
```

Public access: `miniproto.errors.CredentialInvalid`.

[Schema sources](/reference/telegram/#provenance)
