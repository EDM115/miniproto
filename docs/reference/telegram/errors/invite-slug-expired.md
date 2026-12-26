---
title: "INVITE_SLUG_EXPIRED"
description: "The specified chat folder link has expired."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:INVITE_SLUG_EXPIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified chat folder link has expired.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`chatlists.checkChatlistInvite()`](/reference/telegram/functions/chatlists/check-chatlist-invite/), [`chatlists.deleteExportedInvite()`](/reference/telegram/functions/chatlists/delete-exported-invite/), [`chatlists.editExportedInvite()`](/reference/telegram/functions/chatlists/edit-exported-invite/), [`chatlists.joinChatlistInvite()`](/reference/telegram/functions/chatlists/join-chatlist-invite/)

## Python error class

```python
from miniproto.errors import InviteSlugExpired
```

Public access: `miniproto.errors.InviteSlugExpired`.

[Schema sources](/reference/telegram/#provenance)
