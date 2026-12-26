---
title: "PASSKEY_ORIGIN_MISMATCH"
description: "Third-party clients currently don't support passkeys even when changing the origin."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PASSKEY_ORIGIN_MISMATCH"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Third-party clients currently don't support passkeys even when changing the origin.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.registerPasskey()`](/reference/telegram/functions/account/register-passkey/), [`auth.finishPasskeyLogin()`](/reference/telegram/functions/auth/finish-passkey-login/)

## Python error class

```python
from miniproto.errors import PasskeyOriginMismatch
```

Public access: `miniproto.errors.PasskeyOriginMismatch`.

[Schema sources](/reference/telegram/#provenance)
