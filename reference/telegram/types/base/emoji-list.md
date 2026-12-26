# emojiList

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/emoji-list/

## Signature

```tl
emojiList#7a1e11d1 hash:long document_id:Vector<long> = EmojiList;
```

## Result type

`EmojiList`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| document_id | Vector<long> | — | — |  |

## Python binding

```python
from miniproto.raw.types import EmojiList
```

Public access: `miniproto.raw.types.EmojiList`.

## Result family

[`EmojiList`](https://edm115.github.io/miniproto/reference/telegram/types/results/emoji-list.md)

## Relationships

- Result family: [`EmojiList`](https://edm115.github.io/miniproto/reference/telegram/types/results/emoji-list.md)
- Related constructors: [`emojiListNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/base/emoji-list-not-modified.md)
- Returned by: [`account.getChannelRestrictedStatusEmojis()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-channel-restricted-status-emojis.md), [`account.getDefaultBackgroundEmojis()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-default-background-emojis.md), [`account.getDefaultGroupPhotoEmojis()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-default-group-photo-emojis.md), [`account.getDefaultProfilePhotoEmojis()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-default-profile-photo-emojis.md), [`messages.searchCustomEmoji()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/search-custom-emoji.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
