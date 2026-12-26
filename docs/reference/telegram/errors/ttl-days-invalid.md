---
title: "TTL_DAYS_INVALID"
description: "The provided TTL is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:TTL_DAYS_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided TTL is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.setAccountTTL()`](/reference/telegram/functions/account/set-account-ttl/), [`account.setAuthorizationTTL()`](/reference/telegram/functions/account/set-authorization-ttl/)

## Python error class

```python
from miniproto.errors import TtlDaysInvalid
```

Public access: `miniproto.errors.TtlDaysInvalid`.

[Schema sources](/reference/telegram/#provenance)
