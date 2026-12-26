# messages.savedDialogsSlice

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-dialogs-slice/

## Signature

```tl
messages.savedDialogsSlice#44ba9dd9 count:int dialogs:Vector<SavedDialog> messages:Vector<Message> chats:Vector<Chat> users:Vector<User> = messages.SavedDialogs;
```

## Result type

`messages.SavedDialogs`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |
| dialogs | Vector<SavedDialog> | — | — |  |
| messages | Vector<Message> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesSavedDialogsSlice
```

Public access: `miniproto.raw.types.MessagesSavedDialogsSlice`.

## Result family

[`messages.SavedDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-saved-dialogs.md)

## Relationships

- Result family: [`messages.SavedDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-saved-dialogs.md)
- Related constructors: [`messages.savedDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-dialogs.md), [`messages.savedDialogsNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-dialogs-not-modified.md)
- Returned by: [`messages.getPinnedSavedDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-pinned-saved-dialogs.md), [`messages.getSavedDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-saved-dialogs.md), [`messages.getSavedDialogsByID()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-saved-dialogs-by-id.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
