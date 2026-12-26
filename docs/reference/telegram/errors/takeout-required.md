---
title: "TAKEOUT_REQUIRED"
description: "A [takeout](https://core.telegram.org/api/takeout) session needs to be initialized first, [see here &raquo; for more info](https://core.telegram.org/api/takeout)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:TAKEOUT_REQUIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

A [takeout](https://core.telegram.org/api/takeout) session needs to be initialized first, [see here &raquo; for more info](https://core.telegram.org/api/takeout).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`contacts.getSaved()`](/reference/telegram/functions/contacts/get-saved/)

## Python error class

```python
from miniproto.errors import TakeoutRequired
```

Public access: `miniproto.errors.TakeoutRequired`.

[Schema sources](/reference/telegram/#provenance)
