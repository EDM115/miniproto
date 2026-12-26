---
title: "TAKEOUT_INVALID"
description: "The specified takeout ID is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:TAKEOUT_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified takeout ID is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.getLeftChannels()`](/reference/telegram/functions/channels/get-left-channels/), [`contacts.getSaved()`](/reference/telegram/functions/contacts/get-saved/), [`messages.getDialogs()`](/reference/telegram/functions/messages/get-dialogs/), [`messages.getHistory()`](/reference/telegram/functions/messages/get-history/), [`messages.search()`](/reference/telegram/functions/messages/search/)

## Python error class

```python
from miniproto.errors import TakeoutInvalid
```

Public access: `miniproto.errors.TakeoutInvalid`.

[Schema sources](/reference/telegram/#provenance)
