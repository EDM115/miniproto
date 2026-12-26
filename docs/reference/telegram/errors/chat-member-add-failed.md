---
title: "CHAT_MEMBER_ADD_FAILED"
description: "Could not add participants."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHAT_MEMBER_ADD_FAILED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Could not add participants.

## Error details

- code: 400
- parameterized: no
- mapped methods: `channels.editCreator` (unavailable in this API snapshot), [`channels.inviteToChannel()`](/reference/telegram/functions/channels/invite-to-channel/), [`messages.addChatUser()`](/reference/telegram/functions/messages/add-chat-user/), [`messages.createChat()`](/reference/telegram/functions/messages/create-chat/), [`messages.editChatCreator()`](/reference/telegram/functions/messages/edit-chat-creator/)

## Python error class

```python
from miniproto.errors import ChatMemberAddFailed
```

Public access: `miniproto.errors.ChatMemberAddFailed`.

[Schema sources](/reference/telegram/#provenance)
