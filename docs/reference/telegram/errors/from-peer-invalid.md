---
title: "FROM_PEER_INVALID"
description: "The specified from_id is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:FROM_PEER_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified from_id is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.search()`](/reference/telegram/functions/messages/search/)

## Python error class

```python
from miniproto.errors import FromPeerInvalid
```

Public access: `miniproto.errors.FromPeerInvalid`.

[Schema sources](/reference/telegram/#provenance)
