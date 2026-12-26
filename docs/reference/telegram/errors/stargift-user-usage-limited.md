---
title: "STARGIFT_USER_USAGE_LIMITED"
description: "You've reached the starGift.limited_per_user limit, you can't buy any more gifts of this type."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STARGIFT_USER_USAGE_LIMITED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You've reached the starGift.limited_per_user limit, you can't buy any more gifts of this type.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.sendStarsForm()`](/reference/telegram/functions/payments/send-stars-form/)

## Python error class

```python
from miniproto.errors import StargiftUserUsageLimited
```

Public access: `miniproto.errors.StargiftUserUsageLimited`.

[Schema sources](/reference/telegram/#provenance)
