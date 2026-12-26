---
title: "ADMINS_TOO_MUCH"
description: "There are too many admins."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:ADMINS_TOO_MUCH"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

There are too many admins.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editAdmin()`](/reference/telegram/functions/channels/edit-admin/)

## Python error class

```python
from miniproto.errors import AdminsTooMuch
```

Public access: `miniproto.errors.AdminsTooMuch`.

[Schema sources](/reference/telegram/#provenance)
