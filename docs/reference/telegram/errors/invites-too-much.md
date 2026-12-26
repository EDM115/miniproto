---
title: "INVITES_TOO_MUCH"
description: "The maximum number of per-folder invites specified by the `chatlist_invites_limit_default`/`chatlist_invites_limit_premium` [client configuration parameters &raquo;](https://core.telegram.org/api/config#chatlist-invites-limit-default) was reached."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:INVITES_TOO_MUCH"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The maximum number of per-folder invites specified by the `chatlist_invites_limit_default`/`chatlist_invites_limit_premium` [client configuration parameters &raquo;](https://core.telegram.org/api/config#chatlist-invites-limit-default) was reached.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`chatlists.exportChatlistInvite()`](/reference/telegram/functions/chatlists/export-chatlist-invite/)

## Python error class

```python
from miniproto.errors import InvitesTooMuch
```

Public access: `miniproto.errors.InvitesTooMuch`.

[Schema sources](/reference/telegram/#provenance)
