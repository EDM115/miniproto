---
title: "ACCESS_TOKEN_EXPIRED"
description: "Access token expired."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:ACCESS_TOKEN_EXPIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Access token expired.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`auth.importBotAuthorization()`](/reference/telegram/functions/auth/import-bot-authorization/)

## Python error class

```python
from miniproto.errors import AccessTokenExpired
```

Public access: `miniproto.errors.AccessTokenExpired`.

[Schema sources](/reference/telegram/#provenance)
