# account.emojiStatuses

Source: https://edm115.github.io/miniproto/reference/telegram/types/account/emoji-statuses/

## Signature

```tl
account.emojiStatuses#90c467d1 hash:long statuses:Vector<EmojiStatus> = account.EmojiStatuses;
```

## Result type

`account.EmojiStatuses`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| statuses | Vector<EmojiStatus> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountEmojiStatuses
```

Public access: `miniproto.raw.types.AccountEmojiStatuses`.

## Result family

[`account.EmojiStatuses`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-emoji-statuses.md)

## Relationships

- Result family: [`account.EmojiStatuses`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-emoji-statuses.md)
- Related constructors: [`account.emojiStatusesNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/account/emoji-statuses-not-modified.md)
- Returned by: [`account.getChannelDefaultEmojiStatuses()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-channel-default-emoji-statuses.md), [`account.getCollectibleEmojiStatuses()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-collectible-emoji-statuses.md), [`account.getDefaultEmojiStatuses()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-default-emoji-statuses.md), [`account.getRecentEmojiStatuses()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-recent-emoji-statuses.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
