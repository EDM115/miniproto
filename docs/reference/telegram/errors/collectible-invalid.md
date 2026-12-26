---
title: "COLLECTIBLE_INVALID"
description: "The specified collectible is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:COLLECTIBLE_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified collectible is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.updateEmojiStatus()`](/reference/telegram/functions/account/update-emoji-status/), [`fragment.getCollectibleInfo()`](/reference/telegram/functions/fragment/get-collectible-info/)

## Python error class

```python
from miniproto.errors import CollectibleInvalid
```

Public access: `miniproto.errors.CollectibleInvalid`.

[Schema sources](/reference/telegram/#provenance)
