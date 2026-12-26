# INVITE_HASH_EXPIRED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/invite-hash-expired/

The invite link has expired.

## Error details

- code: 400
- parameterized: no
- mapped methods: `channels.exportInvite` (unavailable in this API snapshot), [`channels.joinChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/join-channel.md), [`invokeWithLayer()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-layer.md), [`messages.checkChatInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/check-chat-invite.md), [`messages.deleteExportedChatInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/delete-exported-chat-invite.md), [`messages.editExportedChatInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-exported-chat-invite.md), [`messages.getChatInviteImporters()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-chat-invite-importers.md), [`messages.getExportedChatInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-exported-chat-invite.md), [`messages.hideAllChatJoinRequests()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/hide-all-chat-join-requests.md), [`messages.importChatInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/import-chat-invite.md)

## Python error class

```python
from miniproto.errors import InviteHashExpired
```

Public access: `miniproto.errors.InviteHashExpired`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
