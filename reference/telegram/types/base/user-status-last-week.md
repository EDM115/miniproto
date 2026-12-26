# userStatusLastWeek

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/user-status-last-week/

## Signature

```tl
userStatusLastWeek#541a1d1a flags:# by_me:flags.0?true = UserStatus;
```

## Result type

`UserStatus`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| by_me | flags.0?true | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| by_me | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import UserStatusLastWeek
```

Public access: `miniproto.raw.types.UserStatusLastWeek`.

## Result family

[`UserStatus`](https://edm115.github.io/miniproto/reference/telegram/types/results/user-status.md)

## Relationships

- Result family: [`UserStatus`](https://edm115.github.io/miniproto/reference/telegram/types/results/user-status.md)
- Related constructors: [`userStatusEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-status-empty.md), [`userStatusLastMonth`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-status-last-month.md), [`userStatusOffline`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-status-offline.md), [`userStatusOnline`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-status-online.md), [`userStatusRecently`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-status-recently.md)
- Accepted by: [`contactStatus`](https://edm115.github.io/miniproto/reference/telegram/types/base/contact-status.md), [`updateUserStatus`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-user-status.md), [`user`](https://edm115.github.io/miniproto/reference/telegram/types/base/user.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
