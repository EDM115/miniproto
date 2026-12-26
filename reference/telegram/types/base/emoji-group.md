# emojiGroup

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/emoji-group/

## Signature

```tl
emojiGroup#7a9abda9 title:string icon_emoji_id:long emoticons:Vector<string> = EmojiGroup;
```

## Result type

`EmojiGroup`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| title | string | — | — |  |
| icon_emoji_id | long | — | — |  |
| emoticons | Vector<string> | — | — |  |

## Python binding

```python
from miniproto.raw.types import EmojiGroup
```

Public access: `miniproto.raw.types.EmojiGroup`.

## Result family

[`EmojiGroup`](https://edm115.github.io/miniproto/reference/telegram/types/results/emoji-group.md)

## Relationships

- Result family: [`EmojiGroup`](https://edm115.github.io/miniproto/reference/telegram/types/results/emoji-group.md)
- Related constructors: [`emojiGroupGreeting`](https://edm115.github.io/miniproto/reference/telegram/types/base/emoji-group-greeting.md), [`emojiGroupPremium`](https://edm115.github.io/miniproto/reference/telegram/types/base/emoji-group-premium.md)
- Accepted by: [`messages.emojiGroups`](https://edm115.github.io/miniproto/reference/telegram/types/messages/emoji-groups.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
