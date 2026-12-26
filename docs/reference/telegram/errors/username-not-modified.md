---
title: "USERNAME_NOT_MODIFIED"
description: "The username was not modified."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:USERNAME_NOT_MODIFIED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The username was not modified.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.reorderUsernames()`](/reference/telegram/functions/account/reorder-usernames/), [`account.toggleUsername()`](/reference/telegram/functions/account/toggle-username/), [`account.updateUsername()`](/reference/telegram/functions/account/update-username/), [`bots.reorderUsernames()`](/reference/telegram/functions/bots/reorder-usernames/), [`bots.toggleUsername()`](/reference/telegram/functions/bots/toggle-username/), [`channels.toggleUsername()`](/reference/telegram/functions/channels/toggle-username/), [`channels.updateUsername()`](/reference/telegram/functions/channels/update-username/)

## Python error class

```python
from miniproto.errors import UsernameNotModified
```

Public access: `miniproto.errors.UsernameNotModified`.

[Schema sources](/reference/telegram/#provenance)
