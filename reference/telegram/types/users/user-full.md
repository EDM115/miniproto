# users.userFull

Source: https://edm115.github.io/miniproto/reference/telegram/types/users/user-full/

## Signature

```tl
users.userFull#3b6d152e full_user:UserFull chats:Vector<Chat> users:Vector<User> = users.UserFull;
```

## Result type

`users.UserFull`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| full_user | UserFull | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import UsersUserFull
```

Public access: `miniproto.raw.types.UsersUserFull`.

## Result family

[`users.UserFull`](https://edm115.github.io/miniproto/reference/telegram/types/results/users-user-full.md)

## Relationships

- Result family: [`users.UserFull`](https://edm115.github.io/miniproto/reference/telegram/types/results/users-user-full.md)
- Returned by: [`users.getFullUser()`](https://edm115.github.io/miniproto/reference/telegram/functions/users/get-full-user.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
