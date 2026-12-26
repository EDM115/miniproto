---
title: "NEW_SALT_INVALID"
description: "The new salt is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:NEW_SALT_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The new salt is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.updatePasswordSettings()`](/reference/telegram/functions/account/update-password-settings/)

## Python error class

```python
from miniproto.errors import NewSaltInvalid
```

Public access: `miniproto.errors.NewSaltInvalid`.

[Schema sources](/reference/telegram/#provenance)
