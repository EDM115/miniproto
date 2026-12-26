# userStatusOnline

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/user-status-online/

## Signature

```tl
userStatusOnline#edb93949 expires:int = UserStatus;
```

## Result type

`UserStatus`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| expires | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import UserStatusOnline
```

Public access: `miniproto.raw.types.UserStatusOnline`.

## Result family

[`UserStatus`](https://edm115.github.io/miniproto/reference/telegram/types/results/user-status.md)

## Relationships

- Result family: [`UserStatus`](https://edm115.github.io/miniproto/reference/telegram/types/results/user-status.md)
- Related constructors: [`userStatusEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-status-empty.md), [`userStatusLastMonth`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-status-last-month.md), [`userStatusLastWeek`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-status-last-week.md), [`userStatusOffline`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-status-offline.md), [`userStatusRecently`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-status-recently.md)
- Accepted by: [`contactStatus`](https://edm115.github.io/miniproto/reference/telegram/types/base/contact-status.md), [`updateUserStatus`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-user-status.md), [`user`](https://edm115.github.io/miniproto/reference/telegram/types/base/user.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
