---
title: "GRAPH_OUTDATED_RELOAD"
description: "The graph is outdated, please get a new async token using stats.getBroadcastStats."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:GRAPH_OUTDATED_RELOAD"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The graph is outdated, please get a new async token using stats.getBroadcastStats.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`stats.loadAsyncGraph()`](/reference/telegram/functions/stats/load-async-graph/)

## Python error class

```python
from miniproto.errors import GraphOutdatedReload
```

Public access: `miniproto.errors.GraphOutdatedReload`.

[Schema sources](/reference/telegram/#provenance)
