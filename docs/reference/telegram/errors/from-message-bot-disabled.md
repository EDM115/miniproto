---
title: "FROM_MESSAGE_BOT_DISABLED"
description: "Bots can't use fromMessage min constructors."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:FROM_MESSAGE_BOT_DISABLED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Bots can't use fromMessage min constructors.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`updates.getChannelDifference()`](/reference/telegram/functions/updates/get-channel-difference/), [`users.getUsers()`](/reference/telegram/functions/users/get-users/)

## Python error class

```python
from miniproto.errors import FromMessageBotDisabled
```

Public access: `miniproto.errors.FromMessageBotDisabled`.

[Schema sources](/reference/telegram/#provenance)
