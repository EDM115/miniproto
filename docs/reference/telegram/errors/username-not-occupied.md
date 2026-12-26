---
title: "USERNAME_NOT_OCCUPIED"
description: "The provided username is not occupied."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:USERNAME_NOT_OCCUPIED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided username is not occupied.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`contacts.resolveUsername()`](/reference/telegram/functions/contacts/resolve-username/)

## Python error class

```python
from miniproto.errors import UsernameNotOccupied
```

Public access: `miniproto.errors.UsernameNotOccupied`.

[Schema sources](/reference/telegram/#provenance)
