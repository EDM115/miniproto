---
title: "USER_ALREADY_PARTICIPANT"
description: "The user is already in the group."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:USER_ALREADY_PARTICIPANT"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The user is already in the group.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.joinChannel()`](/reference/telegram/functions/channels/join-channel/), [`messages.addChatUser()`](/reference/telegram/functions/messages/add-chat-user/), [`messages.hideChatJoinRequest()`](/reference/telegram/functions/messages/hide-chat-join-request/), [`messages.importChatInvite()`](/reference/telegram/functions/messages/import-chat-invite/)

## Python error class

```python
from miniproto.errors import UserAlreadyParticipant
```

Public access: `miniproto.errors.UserAlreadyParticipant`.

[Schema sources](/reference/telegram/#provenance)
