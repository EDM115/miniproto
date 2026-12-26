---
title: "BROADCAST_REQUIRED"
description: "This method can only be called on a channel, please use stats.getMegagroupStats for supergroups."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BROADCAST_REQUIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

This method can only be called on a channel, please use stats.getMegagroupStats for supergroups.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`stats.getBroadcastStats()`](/reference/telegram/functions/stats/get-broadcast-stats/)

## Python error class

```python
from miniproto.errors import BroadcastRequired
```

Public access: `miniproto.errors.BroadcastRequired`.

[Schema sources](/reference/telegram/#provenance)
