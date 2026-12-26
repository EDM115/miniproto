# USER_PRIVACY_RESTRICTED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/user-privacy-restricted/

The user's privacy settings do not allow you to do this.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`channels.editAdmin()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/edit-admin.md), `channels.editCreator` (unavailable in this API snapshot), [`channels.inviteToChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/invite-to-channel.md), [`help.getConfig()`](https://edm115.github.io/miniproto/reference/telegram/functions/help/get-config.md), [`messages.addChatUser()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/add-chat-user.md), [`messages.editChatCreator()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-chat-creator.md), [`messages.getOutboxReadDate()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-outbox-read-date.md), [`phone.requestCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/request-call.md)

## Python error class

```python
from miniproto.errors import UserPrivacyRestricted
```

Public access: `miniproto.errors.UserPrivacyRestricted`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
