# INVITE_FORBIDDEN_WITH_JOINAS

Source: https://edm115.github.io/miniproto/reference/telegram/errors/invite-forbidden-with-joinas/

If the user has anonymously joined a group call as a channel, they can't invite other users to the group call because that would cause deanonymization, because the invite would be sent using the original user ID, not the anonymized channel ID.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`phone.inviteToGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/invite-to-group-call.md)

## Python error class

```python
from miniproto.errors import InviteForbiddenWithJoinas
```

Public access: `miniproto.errors.InviteForbiddenWithJoinas`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
