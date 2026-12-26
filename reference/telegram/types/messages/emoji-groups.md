# messages.emojiGroups

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/emoji-groups/

## Signature

```tl
messages.emojiGroups#881fb94b hash:int groups:Vector<EmojiGroup> = messages.EmojiGroups;
```

## Result type

`messages.EmojiGroups`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — |  |
| groups | Vector<EmojiGroup> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesEmojiGroups
```

Public access: `miniproto.raw.types.MessagesEmojiGroups`.

## Result family

[`messages.EmojiGroups`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-emoji-groups.md)

## Relationships

- Result family: [`messages.EmojiGroups`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-emoji-groups.md)
- Related constructors: [`messages.emojiGroupsNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/emoji-groups-not-modified.md)
- Returned by: [`messages.getEmojiGroups()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-emoji-groups.md), [`messages.getEmojiProfilePhotoGroups()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-emoji-profile-photo-groups.md), [`messages.getEmojiStatusGroups()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-emoji-status-groups.md), [`messages.getEmojiStickerGroups()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-emoji-sticker-groups.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
