---
title: "TAKEOUT_REQUIRED"
description: "A [takeout](https://core.telegram.org/api/takeout) session needs to be initialized first, [see here &raquo; for more info](https://core.telegram.org/api/takeout)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:TAKEOUT_REQUIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

A [takeout](https://core.telegram.org/api/takeout) session needs to be initialized first, [see here &raquo; for more info](https://core.telegram.org/api/takeout).

## Error details

- code: 403
- parameterized: no
- mapped methods: [`account.finishTakeoutSession()`](/reference/telegram/functions/account/finish-takeout-session/), [`channels.getLeftChannels()`](/reference/telegram/functions/channels/get-left-channels/), [`contacts.getSaved()`](/reference/telegram/functions/contacts/get-saved/)

## Python error class

```python
from miniproto.errors import TakeoutRequired403
```

Public access: `miniproto.errors.TakeoutRequired403`.

[Schema sources](/reference/telegram/#provenance)
