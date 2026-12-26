---
title: "SELF_DELETE_RESTRICTED"
description: "Business bots can't delete messages just for the user, `revoke` **must** be set."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:SELF_DELETE_RESTRICTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Business bots can't delete messages just for the user, `revoke` **must** be set.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.deleteMessages()`](/reference/telegram/functions/messages/delete-messages/)

## Python error class

```python
from miniproto.errors import SelfDeleteRestricted
```

Public access: `miniproto.errors.SelfDeleteRestricted`.

[Schema sources](/reference/telegram/#provenance)
