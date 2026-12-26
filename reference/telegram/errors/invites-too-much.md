# INVITES_TOO_MUCH

Source: https://edm115.github.io/miniproto/reference/telegram/errors/invites-too-much/

The maximum number of per-folder invites specified by the `chatlist_invites_limit_default`/`chatlist_invites_limit_premium` [client configuration parameters &raquo;](https://core.telegram.org/api/config#chatlist-invites-limit-default) was reached.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`chatlists.exportChatlistInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/export-chatlist-invite.md)

## Python error class

```python
from miniproto.errors import InvitesTooMuch
```

Public access: `miniproto.errors.InvitesTooMuch`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
