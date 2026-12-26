---
title: "help.userInfo"
description: "Telegram type help.userInfo returning help.UserInfo."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "help.userInfo"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 238
schema_source: "tdlib"
constructor_id: "0x01eb3758"
---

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

[`help.UserInfo`](/reference/telegram/types/results/help-user-info/)

## Relationships

- Result family: [`help.UserInfo`](/reference/telegram/types/results/help-user-info/)
- Related constructors: [`help.userInfoEmpty`](/reference/telegram/types/help/user-info-empty/)
- Returned by: [`help.editUserInfo()`](/reference/telegram/functions/help/edit-user-info/), [`help.getUserInfo()`](/reference/telegram/functions/help/get-user-info/)

[Schema sources](/reference/telegram/#provenance)
