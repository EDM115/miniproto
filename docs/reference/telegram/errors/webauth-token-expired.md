---
title: "WEBAUTH_TOKEN_EXPIRED"
description: "The specified auth token has expired."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:WEBAUTH_TOKEN_EXPIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified auth token has expired.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`auth.importWebTokenAuthorization()`](/reference/telegram/functions/auth/import-web-token-authorization/)

## Python error class

```python
from miniproto.errors import WebauthTokenExpired
```

Public access: `miniproto.errors.WebauthTokenExpired`.

[Schema sources](/reference/telegram/#provenance)
