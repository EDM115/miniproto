---
title: "COLLECTIBLE_NOT_FOUND"
description: "The specified collectible could not be found."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:COLLECTIBLE_NOT_FOUND"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified collectible could not be found.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`fragment.getCollectibleInfo()`](/reference/telegram/functions/fragment/get-collectible-info/)

## Python error class

```python
from miniproto.errors import CollectibleNotFound
```

Public access: `miniproto.errors.CollectibleNotFound`.

[Schema sources](/reference/telegram/#provenance)
