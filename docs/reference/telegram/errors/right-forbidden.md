---
title: "RIGHT_FORBIDDEN"
description: "Your admin rights do not allow you to do this."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:RIGHT_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Your admin rights do not allow you to do this.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`channels.editAdmin()`](/reference/telegram/functions/channels/edit-admin/)

## Python error class

```python
from miniproto.errors import RightForbidden
```

Public access: `miniproto.errors.RightForbidden`.

[Schema sources](/reference/telegram/#provenance)
