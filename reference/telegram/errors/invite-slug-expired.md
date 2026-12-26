# INVITE_SLUG_EXPIRED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/invite-slug-expired/

The specified chat folder link has expired.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`chatlists.checkChatlistInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/check-chatlist-invite.md), [`chatlists.deleteExportedInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/delete-exported-invite.md), [`chatlists.editExportedInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/edit-exported-invite.md), [`chatlists.joinChatlistInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/join-chatlist-invite.md)

## Python error class

```python
from miniproto.errors import InviteSlugExpired
```

Public access: `miniproto.errors.InviteSlugExpired`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
