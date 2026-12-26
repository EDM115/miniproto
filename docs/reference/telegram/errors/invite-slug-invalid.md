---
title: "INVITE_SLUG_INVALID"
description: "The specified invitation slug is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:INVITE_SLUG_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified invitation slug is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`chatlists.deleteExportedInvite()`](/reference/telegram/functions/chatlists/delete-exported-invite/)

## Python error class

```python
from miniproto.errors import InviteSlugInvalid
```

Public access: `miniproto.errors.InviteSlugInvalid`.

[Schema sources](/reference/telegram/#provenance)
