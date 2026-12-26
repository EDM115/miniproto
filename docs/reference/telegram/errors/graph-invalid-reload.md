---
title: "GRAPH_INVALID_RELOAD"
description: "Invalid graph token provided, please reload the stats and provide the updated token."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:GRAPH_INVALID_RELOAD"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Invalid graph token provided, please reload the stats and provide the updated token.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`stats.loadAsyncGraph()`](/reference/telegram/functions/stats/load-async-graph/)

## Python error class

```python
from miniproto.errors import GraphInvalidReload
```

Public access: `miniproto.errors.GraphInvalidReload`.

[Schema sources](/reference/telegram/#provenance)
