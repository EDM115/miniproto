---
title: "SHORT_NAME_INVALID"
description: "The specified short name is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:SHORT_NAME_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified short name is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`stickers.checkShortName()`](/reference/telegram/functions/stickers/check-short-name/)

## Python error class

```python
from miniproto.errors import ShortNameInvalid
```

Public access: `miniproto.errors.ShortNameInvalid`.

[Schema sources](/reference/telegram/#provenance)
