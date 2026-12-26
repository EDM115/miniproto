---
title: "ACCESS_DENIED"
description: "The account was deactivated, or is a bot/service account."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:ACCESS_DENIED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The account was deactivated, or is a bot/service account.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`account.initPasskeyRegistration()`](/reference/telegram/functions/account/init-passkey-registration/)

## Python error class

```python
from miniproto.errors import AccessDenied
```

Public access: `miniproto.errors.AccessDenied`.

[Schema sources](/reference/telegram/#provenance)
