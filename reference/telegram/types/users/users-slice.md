# users.usersSlice

Source: https://edm115.github.io/miniproto/reference/telegram/types/users/users-slice/

## Signature

```tl
users.usersSlice#315a4974 count:int users:Vector<User> = users.Users;
```

## Result type

`users.Users`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import UsersUsersSlice
```

Public access: `miniproto.raw.types.UsersUsersSlice`.

## Result family

[`users.Users`](https://edm115.github.io/miniproto/reference/telegram/types/results/users-users.md)

## Relationships

- Result family: [`users.Users`](https://edm115.github.io/miniproto/reference/telegram/types/results/users-users.md)
- Related constructors: [`users.users`](https://edm115.github.io/miniproto/reference/telegram/types/users/users.md)
- Returned by: [`bots.getBotRecommendations()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-bot-recommendations.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
