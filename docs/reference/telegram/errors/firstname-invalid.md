---
title: "FIRSTNAME_INVALID"
description: "The first name is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:FIRSTNAME_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The first name is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.updateProfile()`](/reference/telegram/functions/account/update-profile/), [`auth.signUp()`](/reference/telegram/functions/auth/sign-up/)

## Python error class

```python
from miniproto.errors import FirstnameInvalid
```

Public access: `miniproto.errors.FirstnameInvalid`.

[Schema sources](/reference/telegram/#provenance)
