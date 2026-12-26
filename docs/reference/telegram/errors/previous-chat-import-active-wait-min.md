---
title: "PREVIOUS_CHAT_IMPORT_ACTIVE_WAIT_%dMIN"
description: "Import for this chat is already in progress, wait %d minutes before starting a new one."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:PREVIOUS_CHAT_IMPORT_ACTIVE_WAIT_%dMIN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Import for this chat is already in progress, wait %d minutes before starting a new one.

## Error details

- code: 406
- parameterized: yes
- mapped methods: [`messages.initHistoryImport()`](/reference/telegram/functions/messages/init-history-import/)

## Python error class

```python
from miniproto.errors import PreviousChatImportActiveWaitMin
```

Public access: `miniproto.errors.PreviousChatImportActiveWaitMin`.

[Schema sources](/reference/telegram/#provenance)
