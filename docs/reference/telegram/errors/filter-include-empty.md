---
title: "FILTER_INCLUDE_EMPTY"
description: "The include_peers vector of the filter is empty."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:FILTER_INCLUDE_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The include_peers vector of the filter is empty.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`chatlists.joinChatlistInvite()`](/reference/telegram/functions/chatlists/join-chatlist-invite/), [`chatlists.joinChatlistUpdates()`](/reference/telegram/functions/chatlists/join-chatlist-updates/), [`messages.updateDialogFilter()`](/reference/telegram/functions/messages/update-dialog-filter/)

## Python error class

```python
from miniproto.errors import FilterIncludeEmpty
```

Public access: `miniproto.errors.FilterIncludeEmpty`.

[Schema sources](/reference/telegram/#provenance)
