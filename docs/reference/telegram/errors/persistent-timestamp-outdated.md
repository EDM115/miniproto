---
title: "PERSISTENT_TIMESTAMP_OUTDATED"
description: "Channel internal replication issues, try again later (treat this like an RPC_CALL_FAIL)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "500:PERSISTENT_TIMESTAMP_OUTDATED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Channel internal replication issues, try again later (treat this like an RPC_CALL_FAIL).

## Error details

- code: 500
- parameterized: no
- mapped methods: [`updates.getChannelDifference()`](/reference/telegram/functions/updates/get-channel-difference/)

## Python error class

```python
from miniproto.errors import PersistentTimestampOutdated
```

Public access: `miniproto.errors.PersistentTimestampOutdated`.

[Schema sources](/reference/telegram/#provenance)
