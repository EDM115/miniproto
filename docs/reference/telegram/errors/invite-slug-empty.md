---
title: "INVITE_SLUG_EMPTY"
description: "The specified invite slug is empty."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:INVITE_SLUG_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified invite slug is empty.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`chatlists.checkChatlistInvite()`](/reference/telegram/functions/chatlists/check-chatlist-invite/), [`chatlists.editExportedInvite()`](/reference/telegram/functions/chatlists/edit-exported-invite/), [`chatlists.joinChatlistInvite()`](/reference/telegram/functions/chatlists/join-chatlist-invite/)

## Python error class

```python
from miniproto.errors import InviteSlugEmpty
```

Public access: `miniproto.errors.InviteSlugEmpty`.

[Schema sources](/reference/telegram/#provenance)
