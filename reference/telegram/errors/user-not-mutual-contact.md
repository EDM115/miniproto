# USER_NOT_MUTUAL_CONTACT

Source: https://edm115.github.io/miniproto/reference/telegram/errors/user-not-mutual-contact/

The provided user is not a mutual contact.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editAdmin()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/edit-admin.md), `channels.editCreator` (unavailable in this API snapshot), [`channels.inviteToChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/invite-to-channel.md), [`messages.addChatUser()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/add-chat-user.md), [`messages.checkHistoryImportPeer()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/check-history-import-peer.md), [`messages.editChatCreator()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-chat-creator.md), [`messages.initHistoryImport()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/init-history-import.md)

## Python error class

```python
from miniproto.errors import UserNotMutualContact
```

Public access: `miniproto.errors.UserNotMutualContact`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
