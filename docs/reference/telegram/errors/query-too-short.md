---
title: "QUERY_TOO_SHORT"
description: "The query string is too short."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:QUERY_TOO_SHORT"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The query string is too short.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`contacts.search()`](/reference/telegram/functions/contacts/search/)

## Python error class

```python
from miniproto.errors import QueryTooShort
```

Public access: `miniproto.errors.QueryTooShort`.

[Schema sources](/reference/telegram/#provenance)
