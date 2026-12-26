---
title: "MEGAGROUP_REQUIRED"
description: "You can only use this method on a supergroup."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MEGAGROUP_REQUIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can only use this method on a supergroup.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editLocation()`](/reference/telegram/functions/channels/edit-location/), [`stats.getMegagroupStats()`](/reference/telegram/functions/stats/get-megagroup-stats/)

## Python error class

```python
from miniproto.errors import MegagroupRequired
```

Public access: `miniproto.errors.MegagroupRequired`.

[Schema sources](/reference/telegram/#provenance)
