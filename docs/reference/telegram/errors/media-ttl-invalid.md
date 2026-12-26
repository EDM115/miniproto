---
title: "MEDIA_TTL_INVALID"
description: "The specified media TTL is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MEDIA_TTL_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified media TTL is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/)

## Python error class

```python
from miniproto.errors import MediaTtlInvalid
```

Public access: `miniproto.errors.MediaTtlInvalid`.

[Schema sources](/reference/telegram/#provenance)
