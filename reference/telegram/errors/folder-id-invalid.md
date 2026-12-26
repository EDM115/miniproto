# FOLDER_ID_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/folder-id-invalid/

Invalid folder ID.

## Error details

- code: 400
- parameterized: no
- mapped methods: `folders.deleteFolder` (unavailable in this API snapshot), [`folders.editPeerFolders()`](https://edm115.github.io/miniproto/reference/telegram/functions/folders/edit-peer-folders.md), [`messages.getDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-dialogs.md), [`messages.getPinnedDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-pinned-dialogs.md), [`messages.searchGlobal()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/search-global.md)

## Python error class

```python
from miniproto.errors import FolderIdInvalid
```

Public access: `miniproto.errors.FolderIdInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
