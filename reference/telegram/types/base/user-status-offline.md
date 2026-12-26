# userStatusOffline

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/user-status-offline/

## Signature

```tl
userStatusOffline#008c703f was_online:int = UserStatus;
```

## Result type

`UserStatus`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| was_online | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import UserStatusOffline
```

Public access: `miniproto.raw.types.UserStatusOffline`.

## Result family

[`UserStatus`](https://edm115.github.io/miniproto/reference/telegram/types/results/user-status.md)

## Relationships

- Result family: [`UserStatus`](https://edm115.github.io/miniproto/reference/telegram/types/results/user-status.md)
- Related constructors: [`userStatusEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-status-empty.md), [`userStatusLastMonth`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-status-last-month.md), [`userStatusLastWeek`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-status-last-week.md), [`userStatusOnline`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-status-online.md), [`userStatusRecently`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-status-recently.md)
- Accepted by: [`contactStatus`](https://edm115.github.io/miniproto/reference/telegram/types/base/contact-status.md), [`updateUserStatus`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-user-status.md), [`user`](https://edm115.github.io/miniproto/reference/telegram/types/base/user.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
