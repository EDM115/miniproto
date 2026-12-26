# USER_CHANNELS_TOO_MUCH

Source: https://edm115.github.io/miniproto/reference/telegram/errors/user-channels-too-much-403/

One of the users you tried to add is already in too many channels/supergroups.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`channels.editAdmin()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/edit-admin.md), `channels.editCreator` (unavailable in this API snapshot), [`channels.inviteToChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/invite-to-channel.md), [`messages.editChatCreator()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-chat-creator.md), [`messages.hideChatJoinRequest()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/hide-chat-join-request.md)

## Python error class

```python
from miniproto.errors import UserChannelsTooMuch403
```

Public access: `miniproto.errors.UserChannelsTooMuch403`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
