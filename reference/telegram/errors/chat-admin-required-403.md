# CHAT_ADMIN_REQUIRED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/chat-admin-required-403/

You must be an admin in this chat to do this.

## Error details

- code: 403
- parameterized: no
- mapped methods: `channels.deleteUserHistory` (unavailable in this API snapshot), [`channels.editAdmin()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/edit-admin.md), [`channels.editBanned()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/edit-banned.md), `channels.editForumTopic` (unavailable in this API snapshot), [`channels.editPhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/edit-photo.md), [`channels.editTitle()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/edit-title.md), [`channels.getAdminLog()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-admin-log.md), [`channels.getParticipant()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-participant.md), [`channels.getParticipants()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-participants.md), [`channels.inviteToChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/invite-to-channel.md), [`channels.updateUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/update-username.md), [`messages.addChatUser()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/add-chat-user.md), [`messages.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-message.md), [`messages.forwardMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/forward-messages.md), [`messages.migrateChat()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/migrate-chat.md), [`messages.search()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/search.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`stats.getBroadcastStats()`](https://edm115.github.io/miniproto/reference/telegram/functions/stats/get-broadcast-stats.md), [`stats.getMegagroupStats()`](https://edm115.github.io/miniproto/reference/telegram/functions/stats/get-megagroup-stats.md)

## Python error class

```python
from miniproto.errors import ChatAdminRequired403
```

Public access: `miniproto.errors.ChatAdminRequired403`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
