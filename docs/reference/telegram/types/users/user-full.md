---
title: "users.userFull"
description: "Telegram type users.userFull returning users.UserFull."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "users.userFull"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "users"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3b6d152e"
---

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

[`users.UserFull`](/reference/telegram/types/results/users-user-full/)

## Relationships

- Result family: [`users.UserFull`](/reference/telegram/types/results/users-user-full/)
- Returned by: [`users.getFullUser()`](/reference/telegram/functions/users/get-full-user/)

[Schema sources](/reference/telegram/#provenance)
