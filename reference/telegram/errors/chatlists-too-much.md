# CHATLISTS_TOO_MUCH

Source: https://edm115.github.io/miniproto/reference/telegram/errors/chatlists-too-much/

You have created too many folder links, hitting the `chatlist_invites_limit_default`/`chatlist_invites_limit_premium` [limits &raquo;](https://core.telegram.org/api/config#chatlist-invites-limit-default).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`chatlists.exportChatlistInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/export-chatlist-invite.md), [`chatlists.joinChatlistInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/join-chatlist-invite.md)

## Python error class

```python
from miniproto.errors import ChatlistsTooMuch
```

Public access: `miniproto.errors.ChatlistsTooMuch`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
