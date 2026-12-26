---
title: "CHATLISTS_TOO_MUCH"
description: "You have created too many folder links, hitting the `chatlist_invites_limit_default`/`chatlist_invites_limit_premium` [limits &raquo;](https://core.telegram.org/api/config#chatlist-invites-limit-default)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHATLISTS_TOO_MUCH"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You have created too many folder links, hitting the `chatlist_invites_limit_default`/`chatlist_invites_limit_premium` [limits &raquo;](https://core.telegram.org/api/config#chatlist-invites-limit-default).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`chatlists.exportChatlistInvite()`](/reference/telegram/functions/chatlists/export-chatlist-invite/), [`chatlists.joinChatlistInvite()`](/reference/telegram/functions/chatlists/join-chatlist-invite/)

## Python error class

```python
from miniproto.errors import ChatlistsTooMuch
```

Public access: `miniproto.errors.ChatlistsTooMuch`.

[Schema sources](/reference/telegram/#provenance)
