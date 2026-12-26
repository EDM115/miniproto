---
title: "PERSISTENT_TIMESTAMP_INVALID"
description: "Persistent timestamp invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PERSISTENT_TIMESTAMP_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Persistent timestamp invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`updates.getChannelDifference()`](/reference/telegram/functions/updates/get-channel-difference/), [`updates.getDifference()`](/reference/telegram/functions/updates/get-difference/)

## Python error class

```python
from miniproto.errors import PersistentTimestampInvalid
```

Public access: `miniproto.errors.PersistentTimestampInvalid`.

[Schema sources](/reference/telegram/#provenance)
