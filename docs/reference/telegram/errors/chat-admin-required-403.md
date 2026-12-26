---
title: "CHAT_ADMIN_REQUIRED"
description: "You must be an admin in this chat to do this."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:CHAT_ADMIN_REQUIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You must be an admin in this chat to do this.

## Error details

- code: 403
- parameterized: no
- mapped methods: `channels.deleteUserHistory` (unavailable in this API snapshot), [`channels.editAdmin()`](/reference/telegram/functions/channels/edit-admin/), [`channels.editBanned()`](/reference/telegram/functions/channels/edit-banned/), `channels.editForumTopic` (unavailable in this API snapshot), [`channels.editPhoto()`](/reference/telegram/functions/channels/edit-photo/), [`channels.editTitle()`](/reference/telegram/functions/channels/edit-title/), [`channels.getAdminLog()`](/reference/telegram/functions/channels/get-admin-log/), [`channels.getParticipant()`](/reference/telegram/functions/channels/get-participant/), [`channels.getParticipants()`](/reference/telegram/functions/channels/get-participants/), [`channels.inviteToChannel()`](/reference/telegram/functions/channels/invite-to-channel/), [`channels.updateUsername()`](/reference/telegram/functions/channels/update-username/), [`messages.addChatUser()`](/reference/telegram/functions/messages/add-chat-user/), [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.migrateChat()`](/reference/telegram/functions/messages/migrate-chat/), [`messages.search()`](/reference/telegram/functions/messages/search/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`stats.getBroadcastStats()`](/reference/telegram/functions/stats/get-broadcast-stats/), [`stats.getMegagroupStats()`](/reference/telegram/functions/stats/get-megagroup-stats/)

## Python error class

```python
from miniproto.errors import ChatAdminRequired403
```

Public access: `miniproto.errors.ChatAdminRequired403`.

[Schema sources](/reference/telegram/#provenance)
