---
title: "OAUTH_REQUEST_INVALID"
description: "The specified OAuth request is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "500:OAUTH_REQUEST_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified OAuth request is invalid.

## Error details

- code: 500
- parameterized: no
- mapped methods: [`messages.requestUrlAuth()`](/reference/telegram/functions/messages/request-url-auth/)

## Python error class

```python
from miniproto.errors import OauthRequestInvalid
```

Public access: `miniproto.errors.OauthRequestInvalid`.

[Schema sources](/reference/telegram/#provenance)
