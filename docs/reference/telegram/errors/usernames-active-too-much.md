---
title: "USERNAMES_ACTIVE_TOO_MUCH"
description: "The maximum number of active usernames was reached."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:USERNAMES_ACTIVE_TOO_MUCH"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The maximum number of active usernames was reached.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.toggleUsername()`](/reference/telegram/functions/account/toggle-username/), [`channels.toggleUsername()`](/reference/telegram/functions/channels/toggle-username/)

## Python error class

```python
from miniproto.errors import UsernamesActiveTooMuch
```

Public access: `miniproto.errors.UsernamesActiveTooMuch`.

[Schema sources](/reference/telegram/#provenance)
