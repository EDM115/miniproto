---
title: "USERS_TOO_MUCH"
description: "The maximum number of users has been exceeded (to create a chat, for example)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:USERS_TOO_MUCH"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The maximum number of users has been exceeded (to create a chat, for example).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editAdmin()`](/reference/telegram/functions/channels/edit-admin/), `channels.editCreator` (unavailable in this API snapshot), [`channels.inviteToChannel()`](/reference/telegram/functions/channels/invite-to-channel/), [`channels.joinChannel()`](/reference/telegram/functions/channels/join-channel/), [`messages.addChatUser()`](/reference/telegram/functions/messages/add-chat-user/), [`messages.editChatCreator()`](/reference/telegram/functions/messages/edit-chat-creator/), [`messages.importChatInvite()`](/reference/telegram/functions/messages/import-chat-invite/)

## Python error class

```python
from miniproto.errors import UsersTooMuch
```

Public access: `miniproto.errors.UsersTooMuch`.

[Schema sources](/reference/telegram/#provenance)
