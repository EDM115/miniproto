# messages.dialogsSlice

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs-slice/

## Signature

```tl
messages.dialogsSlice#d1747044 flags:# count:int topics:flags.0?Vector<ForumTopic> dialogs:Vector<Dialog> messages:Vector<Message> chats:Vector<Chat> users:Vector<User> = messages.Dialogs;
```

## Result type

`messages.Dialogs`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| count | int | — | — |  |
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
from miniproto.raw.types import MessagesDialogsSlice
```

Public access: `miniproto.raw.types.MessagesDialogsSlice`.

## Result family

[`messages.Dialogs`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-dialogs.md)

## Relationships

- Result family: [`messages.Dialogs`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-dialogs.md)
- Related constructors: [`messages.dialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs.md), [`messages.dialogsNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs-not-modified.md)
- Returned by: [`messages.getDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-dialogs.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
