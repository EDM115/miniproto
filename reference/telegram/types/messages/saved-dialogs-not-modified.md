# messages.savedDialogsNotModified

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-dialogs-not-modified/

## Signature

```tl
messages.savedDialogsNotModified#c01f6fe8 count:int = messages.SavedDialogs;
```

## Result type

`messages.SavedDialogs`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesSavedDialogsNotModified
```

Public access: `miniproto.raw.types.MessagesSavedDialogsNotModified`.

## Result family

[`messages.SavedDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-saved-dialogs.md)

## Relationships

- Result family: [`messages.SavedDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-saved-dialogs.md)
- Related constructors: [`messages.savedDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-dialogs.md), [`messages.savedDialogsSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-dialogs-slice.md)
- Returned by: [`messages.getPinnedSavedDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-pinned-saved-dialogs.md), [`messages.getSavedDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-saved-dialogs.md), [`messages.getSavedDialogsByID()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-saved-dialogs-by-id.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
