---
title: "BOTS_TOO_MUCH"
description: "There are too many bots in this chat/channel."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BOTS_TOO_MUCH"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

There are too many bots in this chat/channel.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editAdmin()`](/reference/telegram/functions/channels/edit-admin/), [`channels.inviteToChannel()`](/reference/telegram/functions/channels/invite-to-channel/)

## Python error class

```python
from miniproto.errors import BotsTooMuch
```

Public access: `miniproto.errors.BotsTooMuch`.

[Schema sources](/reference/telegram/#provenance)
