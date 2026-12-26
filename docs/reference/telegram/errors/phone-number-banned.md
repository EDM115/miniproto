---
title: "PHONE_NUMBER_BANNED"
description: "The provided phone number is banned from telegram."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PHONE_NUMBER_BANNED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided phone number is banned from telegram.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.sendChangePhoneCode()`](/reference/telegram/functions/account/send-change-phone-code/), `auth.checkPhone` (unavailable in this API snapshot), [`auth.sendCode()`](/reference/telegram/functions/auth/send-code/)

## Python error class

```python
from miniproto.errors import PhoneNumberBanned
```

Public access: `miniproto.errors.PhoneNumberBanned`.

[Schema sources](/reference/telegram/#provenance)
