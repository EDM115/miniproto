---
title: "USER_NOT_PARTICIPANT"
description: "You're not a member of this supergroup/channel."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:USER_NOT_PARTICIPANT"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You're not a member of this supergroup/channel.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.getParticipant()`](/reference/telegram/functions/channels/get-participant/), [`channels.leaveChannel()`](/reference/telegram/functions/channels/leave-channel/), [`messages.deleteChatUser()`](/reference/telegram/functions/messages/delete-chat-user/), [`messages.editChatAdmin()`](/reference/telegram/functions/messages/edit-chat-admin/), [`updates.getDifference()`](/reference/telegram/functions/updates/get-difference/)

## Python error class

```python
from miniproto.errors import UserNotParticipant
```

Public access: `miniproto.errors.UserNotParticipant`.

[Schema sources](/reference/telegram/#provenance)
