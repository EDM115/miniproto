---
title: "FRESH_RESET_AUTHORISATION_FORBIDDEN"
description: "You can't logout other sessions if less than 24 hours have passed since you logged on the current session."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:FRESH_RESET_AUTHORISATION_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't logout other sessions if less than 24 hours have passed since you logged on the current session.

## Error details

- code: 406
- parameterized: no
- mapped methods: [`account.initPasskeyRegistration()`](/reference/telegram/functions/account/init-passkey-registration/), [`account.resetAuthorization()`](/reference/telegram/functions/account/reset-authorization/), [`account.setAuthorizationTTL()`](/reference/telegram/functions/account/set-authorization-ttl/), [`auth.resetAuthorizations()`](/reference/telegram/functions/auth/reset-authorizations/)

## Python error class

```python
from miniproto.errors import FreshResetAuthorisationForbidden
```

Public access: `miniproto.errors.FreshResetAuthorisationForbidden`.

[Schema sources](/reference/telegram/#provenance)
