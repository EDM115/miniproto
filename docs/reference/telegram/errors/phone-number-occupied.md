---
title: "PHONE_NUMBER_OCCUPIED"
description: "The phone number is already in use."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PHONE_NUMBER_OCCUPIED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The phone number is already in use.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.changePhone()`](/reference/telegram/functions/account/change-phone/), [`account.sendChangePhoneCode()`](/reference/telegram/functions/account/send-change-phone-code/), [`auth.signUp()`](/reference/telegram/functions/auth/sign-up/)

## Python error class

```python
from miniproto.errors import PhoneNumberOccupied
```

Public access: `miniproto.errors.PhoneNumberOccupied`.

[Schema sources](/reference/telegram/#provenance)
