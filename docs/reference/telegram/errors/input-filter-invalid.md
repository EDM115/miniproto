---
title: "INPUT_FILTER_INVALID"
description: "The specified filter is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:INPUT_FILTER_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified filter is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.search()`](/reference/telegram/functions/messages/search/), [`messages.searchGlobal()`](/reference/telegram/functions/messages/search-global/)

## Python error class

```python
from miniproto.errors import InputFilterInvalid
```

Public access: `miniproto.errors.InputFilterInvalid`.

[Schema sources](/reference/telegram/#provenance)
