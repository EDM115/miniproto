---
title: "URL_EXPIRED"
description: "The specified OAuth request has expired."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:URL_EXPIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified OAuth request has expired.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.requestUrlAuth()`](/reference/telegram/functions/messages/request-url-auth/)

## Python error class

```python
from miniproto.errors import UrlExpired
```

Public access: `miniproto.errors.UrlExpired`.

[Schema sources](/reference/telegram/#provenance)
