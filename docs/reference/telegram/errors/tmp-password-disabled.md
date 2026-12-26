---
title: "TMP_PASSWORD_DISABLED"
description: "The temporary password is disabled."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:TMP_PASSWORD_DISABLED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The temporary password is disabled.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.getTmpPassword()`](/reference/telegram/functions/account/get-tmp-password/)

## Python error class

```python
from miniproto.errors import TmpPasswordDisabled
```

Public access: `miniproto.errors.TmpPasswordDisabled`.

[Schema sources](/reference/telegram/#provenance)
