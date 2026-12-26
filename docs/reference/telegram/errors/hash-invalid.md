---
title: "HASH_INVALID"
description: "The provided hash is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:HASH_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided hash is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.changeAuthorizationSettings()`](/reference/telegram/functions/account/change-authorization-settings/), [`account.resetAuthorization()`](/reference/telegram/functions/account/reset-authorization/), [`account.resetWebAuthorization()`](/reference/telegram/functions/account/reset-web-authorization/), [`account.sendConfirmPhoneCode()`](/reference/telegram/functions/account/send-confirm-phone-code/)

## Python error class

```python
from miniproto.errors import HashInvalid
```

Public access: `miniproto.errors.HashInvalid`.

[Schema sources](/reference/telegram/#provenance)
