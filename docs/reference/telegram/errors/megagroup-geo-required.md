---
title: "MEGAGROUP_GEO_REQUIRED"
description: "This method can only be invoked on a geogroup."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MEGAGROUP_GEO_REQUIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

This method can only be invoked on a geogroup.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editLocation()`](/reference/telegram/functions/channels/edit-location/)

## Python error class

```python
from miniproto.errors import MegagroupGeoRequired
```

Public access: `miniproto.errors.MegagroupGeoRequired`.

[Schema sources](/reference/telegram/#provenance)
