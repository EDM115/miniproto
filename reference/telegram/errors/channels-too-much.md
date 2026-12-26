# CHANNELS_TOO_MUCH

Source: https://edm115.github.io/miniproto/reference/telegram/errors/channels-too-much/

You have joined too many channels/supergroups.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.createChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/create-channel.md), [`channels.joinChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/join-channel.md), [`chatlists.joinChatlistInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/join-chatlist-invite.md), [`messages.hideAllChatJoinRequests()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/hide-all-chat-join-requests.md), [`messages.hideChatJoinRequest()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/hide-chat-join-request.md), [`messages.importChatInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/import-chat-invite.md), [`messages.migrateChat()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/migrate-chat.md)

## Python error class

```python
from miniproto.errors import ChannelsTooMuch
```

Public access: `miniproto.errors.ChannelsTooMuch`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
