---
title: "CHAT_REVOKE_DATE_UNSUPPORTED"
description: "`min_date` and `max_date` are not available for using with non-user peers."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHAT_REVOKE_DATE_UNSUPPORTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

`min_date` and `max_date` are not available for using with non-user peers.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.deleteHistory()`](/reference/telegram/functions/messages/delete-history/)

## Python error class

```python
from miniproto.errors import ChatRevokeDateUnsupported
```

Public access: `miniproto.errors.ChatRevokeDateUnsupported`.

[Schema sources](/reference/telegram/#provenance)
