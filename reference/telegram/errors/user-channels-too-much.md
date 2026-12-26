# USER_CHANNELS_TOO_MUCH

Source: https://edm115.github.io/miniproto/reference/telegram/errors/user-channels-too-much/

One of the users you tried to add is already in too many channels/supergroups.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.inviteToChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/invite-to-channel.md), [`channels.joinChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/join-channel.md), [`messages.hideAllChatJoinRequests()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/hide-all-chat-join-requests.md), [`messages.hideChatJoinRequest()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/hide-chat-join-request.md), [`messages.importChatInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/import-chat-invite.md)

## Python error class

```python
from miniproto.errors import UserChannelsTooMuch
```

Public access: `miniproto.errors.UserChannelsTooMuch`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
