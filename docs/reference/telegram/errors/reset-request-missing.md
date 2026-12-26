---
title: "RESET_REQUEST_MISSING"
description: "No password reset is in progress."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:RESET_REQUEST_MISSING"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

No password reset is in progress.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.declinePasswordReset()`](/reference/telegram/functions/account/decline-password-reset/)

## Python error class

```python
from miniproto.errors import ResetRequestMissing
```

Public access: `miniproto.errors.ResetRequestMissing`.

[Schema sources](/reference/telegram/#provenance)
