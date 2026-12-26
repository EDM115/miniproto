---
title: "reactionPaid"
description: "Telegram type reactionPaid returning Reaction."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "reactionPaid"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x523da4eb"
---

## Signature

```tl
reactionPaid#523da4eb = Reaction;
```

## Result type

`Reaction`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import ReactionPaid
```

Public access: `miniproto.raw.types.ReactionPaid`.

## Result family

[`Reaction`](/reference/telegram/types/results/reaction/)

## Relationships

- Result family: [`Reaction`](/reference/telegram/types/results/reaction/)
- Related constructors: [`reactionCustomEmoji`](/reference/telegram/types/base/reaction-custom-emoji/), [`reactionEmoji`](/reference/telegram/types/base/reaction-emoji/), [`reactionEmpty`](/reference/telegram/types/base/reaction-empty/)
- Accepted by: [`messages.getMessageReactionsList()`](/reference/telegram/functions/messages/get-message-reactions-list/), [`messages.search()`](/reference/telegram/functions/messages/search/), [`messages.sendReaction()`](/reference/telegram/functions/messages/send-reaction/), [`messages.setDefaultReaction()`](/reference/telegram/functions/messages/set-default-reaction/), [`messages.updateSavedReactionTag()`](/reference/telegram/functions/messages/update-saved-reaction-tag/), [`stories.getStoryReactionsList()`](/reference/telegram/functions/stories/get-story-reactions-list/), [`stories.sendReaction()`](/reference/telegram/functions/stories/send-reaction/), [`chatReactionsSome`](/reference/telegram/types/base/chat-reactions-some/), [`config`](/reference/telegram/types/base/config/), [`mediaAreaSuggestedReaction`](/reference/telegram/types/base/media-area-suggested-reaction/), [`messagePeerReaction`](/reference/telegram/types/base/message-peer-reaction/), [`messages.reactions`](/reference/telegram/types/messages/reactions/), [`reactionCount`](/reference/telegram/types/base/reaction-count/), [`savedReactionTag`](/reference/telegram/types/base/saved-reaction-tag/), [`shareThemeEmojiBackdrop`](/reference/telegram/types/base/share-theme-emoji-backdrop/), [`storyItem`](/reference/telegram/types/base/story-item/), [`storyReaction`](/reference/telegram/types/base/story-reaction/), [`storyView`](/reference/telegram/types/base/story-view/), [`updateBotMessageReaction`](/reference/telegram/types/base/update-bot-message-reaction/), [`updateNewStoryReaction`](/reference/telegram/types/base/update-new-story-reaction/), [`updateSentStoryReaction`](/reference/telegram/types/base/update-sent-story-reaction/)

[Schema sources](/reference/telegram/#provenance)
