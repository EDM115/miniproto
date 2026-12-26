---
title: "FOLDER_ID_INVALID"
description: "Invalid folder ID."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:FOLDER_ID_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Invalid folder ID.

## Error details

- code: 400
- parameterized: no
- mapped methods: `folders.deleteFolder` (unavailable in this API snapshot), [`folders.editPeerFolders()`](/reference/telegram/functions/folders/edit-peer-folders/), [`messages.getDialogs()`](/reference/telegram/functions/messages/get-dialogs/), [`messages.getPinnedDialogs()`](/reference/telegram/functions/messages/get-pinned-dialogs/), [`messages.searchGlobal()`](/reference/telegram/functions/messages/search-global/)

## Python error class

```python
from miniproto.errors import FolderIdInvalid
```

Public access: `miniproto.errors.FolderIdInvalid`.

[Schema sources](/reference/telegram/#provenance)
