# CHANNEL_MONOFORUM_UNSUPPORTED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/channel-monoforum-unsupported/

[Monoforums](https://core.telegram.org/api/channel#monoforums) do not support this feature.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editAdmin()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/edit-admin.md), `channels.editCreator` (unavailable in this API snapshot), `channels.getForumTopics` (unavailable in this API snapshot), [`channels.getParticipants()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-participants.md), [`channels.inviteToChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/invite-to-channel.md), [`channels.joinChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/join-channel.md), [`channels.updatePaidMessagesPrice()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/update-paid-messages-price.md), [`messages.exportChatInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/export-chat-invite.md), [`messages.getPeerSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-peer-settings.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`messages.setTyping()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-typing.md), [`stories.startLive()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/start-live.md), [`users.getUsers()`](https://edm115.github.io/miniproto/reference/telegram/functions/users/get-users.md)

## Python error class

```python
from miniproto.errors import ChannelMonoforumUnsupported
```

Public access: `miniproto.errors.ChannelMonoforumUnsupported`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
