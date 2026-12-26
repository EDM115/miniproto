# USER_CREATOR

Source: https://edm115.github.io/miniproto/reference/telegram/errors/user-creator/

For channels.editAdmin: you've tried to edit the admin rights of the owner, but you're not the owner; for channels.leaveChannel: you can't leave this channel, because you're its creator.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editAdmin()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/edit-admin.md), [`channels.leaveChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/leave-channel.md)

## Python error class

```python
from miniproto.errors import UserCreator
```

Public access: `miniproto.errors.UserCreator`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
