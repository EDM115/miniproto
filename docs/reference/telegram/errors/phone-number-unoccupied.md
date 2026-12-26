---
title: "PHONE_NUMBER_UNOCCUPIED"
description: "The phone number is not yet being used."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PHONE_NUMBER_UNOCCUPIED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The phone number is not yet being used.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`auth.signIn()`](/reference/telegram/functions/auth/sign-in/)

## Python error class

```python
from miniproto.errors import PhoneNumberUnoccupied
```

Public access: `miniproto.errors.PhoneNumberUnoccupied`.

[Schema sources](/reference/telegram/#provenance)
