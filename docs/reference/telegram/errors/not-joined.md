---
title: "NOT_JOINED"
description: "The current user hasn't joined the Peer-to-Peer Login Program."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:NOT_JOINED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The current user hasn't joined the Peer-to-Peer Login Program.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`smsjobs.getStatus()`](/reference/telegram/functions/smsjobs/get-status/), [`smsjobs.leave()`](/reference/telegram/functions/smsjobs/leave/), [`smsjobs.updateSettings()`](/reference/telegram/functions/smsjobs/update-settings/)

## Python error class

```python
from miniproto.errors import NotJoined
```

Public access: `miniproto.errors.NotJoined`.

[Schema sources](/reference/telegram/#provenance)
