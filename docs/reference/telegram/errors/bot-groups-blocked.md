---
title: "BOT_GROUPS_BLOCKED"
description: "This bot can't be added to groups."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BOT_GROUPS_BLOCKED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

This bot can't be added to groups.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editAdmin()`](/reference/telegram/functions/channels/edit-admin/), [`channels.inviteToChannel()`](/reference/telegram/functions/channels/invite-to-channel/), [`messages.addChatUser()`](/reference/telegram/functions/messages/add-chat-user/)

## Python error class

```python
from miniproto.errors import BotGroupsBlocked
```

Public access: `miniproto.errors.BotGroupsBlocked`.

[Schema sources](/reference/telegram/#provenance)
