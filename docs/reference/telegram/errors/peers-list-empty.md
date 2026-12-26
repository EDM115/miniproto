---
title: "PEERS_LIST_EMPTY"
description: "The specified list of peers is empty."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PEERS_LIST_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified list of peers is empty.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`chatlists.editExportedInvite()`](/reference/telegram/functions/chatlists/edit-exported-invite/), [`chatlists.exportChatlistInvite()`](/reference/telegram/functions/chatlists/export-chatlist-invite/)

## Python error class

```python
from miniproto.errors import PeersListEmpty
```

Public access: `miniproto.errors.PeersListEmpty`.

[Schema sources](/reference/telegram/#provenance)
