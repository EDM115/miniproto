---
title: "TASK_ALREADY_EXISTS"
description: "An email reset was already requested."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:TASK_ALREADY_EXISTS"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

An email reset was already requested.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`auth.resetLoginEmail()`](/reference/telegram/functions/auth/reset-login-email/)

## Python error class

```python
from miniproto.errors import TaskAlreadyExists
```

Public access: `miniproto.errors.TaskAlreadyExists`.

[Schema sources](/reference/telegram/#provenance)
