---
title: "FRESH_CHANGE_ADMINS_FORBIDDEN"
description: "You were just elected admin, you can't add or modify other admins yet."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:FRESH_CHANGE_ADMINS_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You were just elected admin, you can't add or modify other admins yet.

## Error details

- code: 406
- parameterized: no
- mapped methods: [`channels.editAdmin()`](/reference/telegram/functions/channels/edit-admin/)

## Python error class

```python
from miniproto.errors import FreshChangeAdminsForbidden406
```

Public access: `miniproto.errors.FreshChangeAdminsForbidden406`.

[Schema sources](/reference/telegram/#provenance)
