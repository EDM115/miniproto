---
title: "USERNAME_PURCHASE_AVAILABLE"
description: "The specified username can be purchased on https://fragment.com."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:USERNAME_PURCHASE_AVAILABLE"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified username can be purchased on https://fragment.com.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.checkUsername()`](/reference/telegram/functions/account/check-username/), [`account.updateUsername()`](/reference/telegram/functions/account/update-username/), [`channels.checkUsername()`](/reference/telegram/functions/channels/check-username/), [`channels.updateUsername()`](/reference/telegram/functions/channels/update-username/)

## Python error class

```python
from miniproto.errors import UsernamePurchaseAvailable
```

Public access: `miniproto.errors.UsernamePurchaseAvailable`.

[Schema sources](/reference/telegram/#provenance)
