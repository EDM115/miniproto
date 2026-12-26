---
title: "users.usersSlice"
description: "Telegram type users.usersSlice returning users.Users."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "users.usersSlice"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "users"
layer: 238
schema_source: "tdlib"
constructor_id: "0x315a4974"
---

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

[`users.Users`](/reference/telegram/types/results/users-users/)

## Relationships

- Result family: [`users.Users`](/reference/telegram/types/results/users-users/)
- Related constructors: [`users.users`](/reference/telegram/types/users/users/)
- Returned by: [`bots.getBotRecommendations()`](/reference/telegram/functions/bots/get-bot-recommendations/)

[Schema sources](/reference/telegram/#provenance)
