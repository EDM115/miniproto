---
title: "CHAT_INVALID"
description: "Invalid chat."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHAT_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Invalid chat.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editPhoto()`](/reference/telegram/functions/channels/edit-photo/), [`channels.editTitle()`](/reference/telegram/functions/channels/edit-title/), [`channels.inviteToChannel()`](/reference/telegram/functions/channels/invite-to-channel/), [`channels.joinChannel()`](/reference/telegram/functions/channels/join-channel/), [`channels.leaveChannel()`](/reference/telegram/functions/channels/leave-channel/), [`messages.addChatUser()`](/reference/telegram/functions/messages/add-chat-user/), [`messages.createChat()`](/reference/telegram/functions/messages/create-chat/), [`messages.importChatInvite()`](/reference/telegram/functions/messages/import-chat-invite/), [`messages.updatePinnedMessage()`](/reference/telegram/functions/messages/update-pinned-message/)

## Python error class

```python
from miniproto.errors import ChatInvalid
```

Public access: `miniproto.errors.ChatInvalid`.

[Schema sources](/reference/telegram/#provenance)
