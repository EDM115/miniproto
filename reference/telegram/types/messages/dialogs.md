# messages.dialogs

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs/

## Signature

```tl
messages.dialogs#2dfdd993 flags:# topics:flags.0?Vector<ForumTopic> dialogs:Vector<Dialog> messages:Vector<Message> chats:Vector<Chat> users:Vector<User> = messages.Dialogs;
```

## Result type

`messages.Dialogs`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| topics | flags.0?Vector<ForumTopic> | flags.0 | — |  |
| dialogs | Vector<Dialog> | — | — |  |
| messages | Vector<Message> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| topics | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesDialogs
```

Public access: `miniproto.raw.types.MessagesDialogs`.

## Result family

[`messages.Dialogs`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-dialogs.md)

## Relationships

- Result family: [`messages.Dialogs`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-dialogs.md)
- Related constructors: [`messages.dialogsNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs-not-modified.md), [`messages.dialogsSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs-slice.md)
- Returned by: [`messages.getDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-dialogs.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
