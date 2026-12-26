---
title: "users.users"
description: "Telegram type users.users returning users.Users."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "users.users"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "users"
layer: 238
schema_source: "tdlib"
constructor_id: "0x62d706b8"
---

## Signature

```tl
users.users#62d706b8 users:Vector<User> = users.Users;
```

## Result type

`users.Users`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import UsersUsers
```

Public access: `miniproto.raw.types.UsersUsers`.

## Result family

[`users.Users`](/reference/telegram/types/results/users-users/)

## Relationships

- Result family: [`users.Users`](/reference/telegram/types/results/users-users/)
- Related constructors: [`users.usersSlice`](/reference/telegram/types/users/users-slice/)
- Returned by: [`bots.getBotRecommendations()`](/reference/telegram/functions/bots/get-bot-recommendations/)

[Schema sources](/reference/telegram/#provenance)
