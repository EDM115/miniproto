---
title: "GRAPH_EXPIRED_RELOAD"
description: "This graph has expired, please obtain a new graph token."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:GRAPH_EXPIRED_RELOAD"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

This graph has expired, please obtain a new graph token.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`stats.loadAsyncGraph()`](/reference/telegram/functions/stats/load-async-graph/)

## Python error class

```python
from miniproto.errors import GraphExpiredReload
```

Public access: `miniproto.errors.GraphExpiredReload`.

[Schema sources](/reference/telegram/#provenance)
