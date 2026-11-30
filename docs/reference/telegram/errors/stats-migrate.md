---
title: "STATS_MIGRATE_%d"
description: "Channel statistics for the specified channel are stored on DC %d, please re-send the query to that DC."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "303:STATS_MIGRATE_%d"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 234
schema_source: "tdlib"
---

Channel statistics for the specified channel are stored on DC %d, please re-send the query to that DC.

## Error details

- code: 303
- parameterized: yes
- mapped methods: No methods are mapped.

## Python error class

```python
from miniproto.errors import StatsMigrate
```

Public access: `miniproto.errors.StatsMigrate`.

[Schema sources](/reference/telegram/#provenance)
