---
title: "SMS_CODE_CREATE_FAILED"
description: "An error occurred while creating the SMS code."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:SMS_CODE_CREATE_FAILED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

An error occurred while creating the SMS code.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`auth.sendCode()`](/reference/telegram/functions/auth/send-code/)

## Python error class

```python
from miniproto.errors import SmsCodeCreateFailed
```

Public access: `miniproto.errors.SmsCodeCreateFailed`.

[Schema sources](/reference/telegram/#provenance)
