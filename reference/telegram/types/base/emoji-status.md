# emojiStatus

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/emoji-status/

## Signature

```tl
emojiStatus#e7ff068a flags:# document_id:long until:flags.0?int = EmojiStatus;
```

## Result type

`EmojiStatus`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| document_id | long | — | — |  |
| until | flags.0?int | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| until | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import EmojiStatus
```

Public access: `miniproto.raw.types.EmojiStatus`.

## Result family

[`EmojiStatus`](https://edm115.github.io/miniproto/reference/telegram/types/results/emoji-status.md)

## Relationships

- Result family: [`EmojiStatus`](https://edm115.github.io/miniproto/reference/telegram/types/results/emoji-status.md)
- Related constructors: [`emojiStatusCollectible`](https://edm115.github.io/miniproto/reference/telegram/types/base/emoji-status-collectible.md), [`emojiStatusEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/emoji-status-empty.md), [`inputEmojiStatusCollectible`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-emoji-status-collectible.md)
- Accepted by: [`account.updateEmojiStatus()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-emoji-status.md), [`bots.updateUserEmojiStatus()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/update-user-emoji-status.md), [`channels.updateEmojiStatus()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/update-emoji-status.md), [`account.emojiStatuses`](https://edm115.github.io/miniproto/reference/telegram/types/account/emoji-statuses.md), [`channel`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel.md), [`channelAdminLogEventActionChangeEmojiStatus`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-change-emoji-status.md), [`updateUserEmojiStatus`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-user-emoji-status.md), [`user`](https://edm115.github.io/miniproto/reference/telegram/types/base/user.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
