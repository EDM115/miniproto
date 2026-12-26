---
title: "USER_INVALID"
description: "Invalid user provided."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:USER_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Invalid user provided.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`help.editUserInfo()`](/reference/telegram/functions/help/edit-user-info/), [`help.getSupportName()`](/reference/telegram/functions/help/get-support-name/), [`help.getUserInfo()`](/reference/telegram/functions/help/get-user-info/)

## Python error class

```python
from miniproto.errors import UserInvalid
```

Public access: `miniproto.errors.UserInvalid`.

[Schema sources](/reference/telegram/#provenance)
