---
title: "SENSITIVE_CHANGE_FORBIDDEN"
description: "You can't change your sensitive content settings."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:SENSITIVE_CHANGE_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't change your sensitive content settings.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`account.setContentSettings()`](/reference/telegram/functions/account/set-content-settings/)

## Python error class

```python
from miniproto.errors import SensitiveChangeForbidden
```

Public access: `miniproto.errors.SensitiveChangeForbidden`.

[Schema sources](/reference/telegram/#provenance)
