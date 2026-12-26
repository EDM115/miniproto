# help.userInfo

Source: https://edm115.github.io/miniproto/reference/telegram/types/help/user-info/

## Signature

```tl
help.userInfo#01eb3758 message:string entities:Vector<MessageEntity> author:string date:int = help.UserInfo;
```

## Result type

`help.UserInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| message | string | — | — |  |
| entities | Vector<MessageEntity> | — | — |  |
| author | string | — | — |  |
| date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import HelpUserInfo
```

Public access: `miniproto.raw.types.HelpUserInfo`.

## Result family

[`help.UserInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-user-info.md)

## Relationships

- Result family: [`help.UserInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-user-info.md)
- Related constructors: [`help.userInfoEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/help/user-info-empty.md)
- Returned by: [`help.editUserInfo()`](https://edm115.github.io/miniproto/reference/telegram/functions/help/edit-user-info.md), [`help.getUserInfo()`](https://edm115.github.io/miniproto/reference/telegram/functions/help/get-user-info.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
