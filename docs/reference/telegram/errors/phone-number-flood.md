---
title: "PHONE_NUMBER_FLOOD"
description: "You asked for the code too many times."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PHONE_NUMBER_FLOOD"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You asked for the code too many times.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`auth.sendCode()`](/reference/telegram/functions/auth/send-code/), [`auth.signUp()`](/reference/telegram/functions/auth/sign-up/)

## Python error class

```python
from miniproto.errors import PhoneNumberFlood
```

Public access: `miniproto.errors.PhoneNumberFlood`.

[Schema sources](/reference/telegram/#provenance)
