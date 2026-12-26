---
title: "MAX_DATE_INVALID"
description: "The specified maximum date is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MAX_DATE_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified maximum date is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.deleteHistory()`](/reference/telegram/functions/messages/delete-history/), [`messages.readEncryptedHistory()`](/reference/telegram/functions/messages/read-encrypted-history/)

## Python error class

```python
from miniproto.errors import MaxDateInvalid
```

Public access: `miniproto.errors.MaxDateInvalid`.

[Schema sources](/reference/telegram/#provenance)
