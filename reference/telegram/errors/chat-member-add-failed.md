# CHAT_MEMBER_ADD_FAILED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/chat-member-add-failed/

Could not add participants.

## Error details

- code: 400
- parameterized: no
- mapped methods: `channels.editCreator` (unavailable in this API snapshot), [`channels.inviteToChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/invite-to-channel.md), [`messages.addChatUser()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/add-chat-user.md), [`messages.createChat()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/create-chat.md), [`messages.editChatCreator()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-chat-creator.md)

## Python error class

```python
from miniproto.errors import ChatMemberAddFailed
```

Public access: `miniproto.errors.ChatMemberAddFailed`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
