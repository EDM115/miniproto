---
title: "FILTER_TITLE_EMPTY"
description: "The title field of the filter is empty."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:FILTER_TITLE_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The title field of the filter is empty.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.updateDialogFilter()`](/reference/telegram/functions/messages/update-dialog-filter/)

## Python error class

```python
from miniproto.errors import FilterTitleEmpty
```

Public access: `miniproto.errors.FilterTitleEmpty`.

[Schema sources](/reference/telegram/#provenance)
