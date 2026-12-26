---
title: "ADMIN_RIGHTS_EMPTY"
description: "The chatAdminRights constructor passed in keyboardButtonRequestPeer.peer_type.user_admin_rights has no rights set (i.e. flags is 0)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:ADMIN_RIGHTS_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The chatAdminRights constructor passed in keyboardButtonRequestPeer.peer_type.user_admin_rights has no rights set (i.e. flags is 0).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/)

## Python error class

```python
from miniproto.errors import AdminRightsEmpty
```

Public access: `miniproto.errors.AdminRightsEmpty`.

[Schema sources](/reference/telegram/#provenance)
