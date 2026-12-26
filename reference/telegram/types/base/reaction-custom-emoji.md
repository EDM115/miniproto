# reactionCustomEmoji

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/reaction-custom-emoji/

## Signature

```tl
reactionCustomEmoji#8935fc73 document_id:long = Reaction;
```

## Result type

`Reaction`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| document_id | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import ReactionCustomEmoji
```

Public access: `miniproto.raw.types.ReactionCustomEmoji`.

## Result family

[`Reaction`](https://edm115.github.io/miniproto/reference/telegram/types/results/reaction.md)

## Relationships

- Result family: [`Reaction`](https://edm115.github.io/miniproto/reference/telegram/types/results/reaction.md)
- Related constructors: [`reactionEmoji`](https://edm115.github.io/miniproto/reference/telegram/types/base/reaction-emoji.md), [`reactionEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/reaction-empty.md), [`reactionPaid`](https://edm115.github.io/miniproto/reference/telegram/types/base/reaction-paid.md)
- Accepted by: [`messages.getMessageReactionsList()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-message-reactions-list.md), [`messages.search()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/search.md), [`messages.sendReaction()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-reaction.md), [`messages.setDefaultReaction()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-default-reaction.md), [`messages.updateSavedReactionTag()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/update-saved-reaction-tag.md), [`stories.getStoryReactionsList()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/get-story-reactions-list.md), [`stories.sendReaction()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/send-reaction.md), [`chatReactionsSome`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-reactions-some.md), [`config`](https://edm115.github.io/miniproto/reference/telegram/types/base/config.md), [`mediaAreaSuggestedReaction`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-suggested-reaction.md), [`messagePeerReaction`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-peer-reaction.md), [`messages.reactions`](https://edm115.github.io/miniproto/reference/telegram/types/messages/reactions.md), [`reactionCount`](https://edm115.github.io/miniproto/reference/telegram/types/base/reaction-count.md), [`savedReactionTag`](https://edm115.github.io/miniproto/reference/telegram/types/base/saved-reaction-tag.md), [`shareThemeEmojiBackdrop`](https://edm115.github.io/miniproto/reference/telegram/types/base/share-theme-emoji-backdrop.md), [`storyItem`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-item.md), [`storyReaction`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-reaction.md), [`storyView`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-view.md), [`updateBotMessageReaction`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-message-reaction.md), [`updateNewStoryReaction`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-new-story-reaction.md), [`updateSentStoryReaction`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-sent-story-reaction.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
