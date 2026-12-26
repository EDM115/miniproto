---
title: "PHONE_PASSWORD_FLOOD"
description: "You have tried logging in too many times."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:PHONE_PASSWORD_FLOOD"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You have tried logging in too many times.

## Error details

- code: 406
- parameterized: no
- mapped methods: [`auth.sendCode()`](/reference/telegram/functions/auth/send-code/)

## Python error class

```python
from miniproto.errors import PhonePasswordFlood
```

Public access: `miniproto.errors.PhonePasswordFlood`.

[Schema sources](/reference/telegram/#provenance)
