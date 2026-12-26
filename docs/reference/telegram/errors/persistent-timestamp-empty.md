---
title: "PERSISTENT_TIMESTAMP_EMPTY"
description: "Persistent timestamp empty."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PERSISTENT_TIMESTAMP_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Persistent timestamp empty.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`updates.getChannelDifference()`](/reference/telegram/functions/updates/get-channel-difference/), [`updates.getDifference()`](/reference/telegram/functions/updates/get-difference/)

## Python error class

```python
from miniproto.errors import PersistentTimestampEmpty
```

Public access: `miniproto.errors.PersistentTimestampEmpty`.

[Schema sources](/reference/telegram/#provenance)
