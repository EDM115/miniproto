---
title: "USERNAME_OCCUPIED"
description: "The provided username is already occupied."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:USERNAME_OCCUPIED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided username is already occupied.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.checkUsername()`](/reference/telegram/functions/account/check-username/), [`account.updateUsername()`](/reference/telegram/functions/account/update-username/), [`bots.checkUsername()`](/reference/telegram/functions/bots/check-username/), [`bots.createBot()`](/reference/telegram/functions/bots/create-bot/), [`channels.checkUsername()`](/reference/telegram/functions/channels/check-username/), [`channels.updateUsername()`](/reference/telegram/functions/channels/update-username/), [`users.getFullUser()`](/reference/telegram/functions/users/get-full-user/)

## Python error class

```python
from miniproto.errors import UsernameOccupied
```

Public access: `miniproto.errors.UsernameOccupied`.

[Schema sources](/reference/telegram/#provenance)
