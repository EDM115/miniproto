# savedDialog

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/saved-dialog/

## Signature

```tl
savedDialog#bd87cb6c flags:# pinned:flags.2?true peer:Peer top_message:int = SavedDialog;
```

## Result type

`SavedDialog`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| pinned | flags.2?true | flags.2 | — |  |
| peer | Peer | — | — |  |
| top_message | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| pinned | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import SavedDialog
```

Public access: `miniproto.raw.types.SavedDialog`.

## Result family

[`SavedDialog`](https://edm115.github.io/miniproto/reference/telegram/types/results/saved-dialog.md)

## Relationships

- Result family: [`SavedDialog`](https://edm115.github.io/miniproto/reference/telegram/types/results/saved-dialog.md)
- Related constructors: [`monoForumDialog`](https://edm115.github.io/miniproto/reference/telegram/types/base/mono-forum-dialog.md)
- Accepted by: [`messages.savedDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-dialogs.md), [`messages.savedDialogsSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-dialogs-slice.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
