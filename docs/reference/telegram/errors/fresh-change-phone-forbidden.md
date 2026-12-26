---
title: "FRESH_CHANGE_PHONE_FORBIDDEN"
description: "You can't change phone number right after logging in, please wait at least 24 hours."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:FRESH_CHANGE_PHONE_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't change phone number right after logging in, please wait at least 24 hours.

## Error details

- code: 406
- parameterized: no
- mapped methods: [`account.sendChangePhoneCode()`](/reference/telegram/functions/account/send-change-phone-code/)

## Python error class

```python
from miniproto.errors import FreshChangePhoneForbidden
```

Public access: `miniproto.errors.FreshChangePhoneForbidden`.

[Schema sources](/reference/telegram/#provenance)
