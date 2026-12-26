---
title: "SEND_CODE_UNAVAILABLE"
description: "Returned when all available options for this type of number were already used (e.g. flash-call, then SMS, then this error might be returned to trigger a second resend)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:SEND_CODE_UNAVAILABLE"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Returned when all available options for this type of number were already used (e.g. flash-call, then SMS, then this error might be returned to trigger a second resend).

## Error details

- code: 406
- parameterized: no
- mapped methods: [`auth.resendCode()`](/reference/telegram/functions/auth/resend-code/)

## Python error class

```python
from miniproto.errors import SendCodeUnavailable
```

Public access: `miniproto.errors.SendCodeUnavailable`.

[Schema sources](/reference/telegram/#provenance)
