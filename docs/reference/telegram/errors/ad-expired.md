---
title: "AD_EXPIRED"
description: "The ad has expired (too old or not found)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:AD_EXPIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 234
schema_source: "tdlib"
---

The ad has expired (too old or not found).

## Error details

- code: 400
- parameterized: no
- mapped methods: `channels.reportSponsoredMessage` (unavailable in this API snapshot)

## Python error class

```python
from miniproto.errors import AdExpired
```

Public access: `miniproto.errors.AdExpired`.

[Schema sources](/reference/telegram/#provenance)
