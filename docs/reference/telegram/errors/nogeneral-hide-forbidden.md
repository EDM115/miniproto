---
title: "NOGENERAL_HIDE_FORBIDDEN"
description: "Only the \"General\" topic with `id=1` can be hidden."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:NOGENERAL_HIDE_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 234
schema_source: "tdlib"
---

Only the "General" topic with `id=1` can be hidden.

## Error details

- code: 400
- parameterized: no
- mapped methods: `channels.editForumTopic` (unavailable in this API snapshot)

## Python error class

```python
from miniproto.errors import NogeneralHideForbidden
```

Public access: `miniproto.errors.NogeneralHideForbidden`.

[Schema sources](/reference/telegram/#provenance)
