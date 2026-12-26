---
title: "ORDER_INVALID"
description: "The specified username order is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:ORDER_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified username order is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.reorderUsernames()`](/reference/telegram/functions/account/reorder-usernames/)

## Python error class

```python
from miniproto.errors import OrderInvalid
```

Public access: `miniproto.errors.OrderInvalid`.

[Schema sources](/reference/telegram/#provenance)
