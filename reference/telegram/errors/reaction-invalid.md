# REACTION_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/reaction-invalid/

The specified reaction is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendReaction()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-reaction.md), [`messages.setChatAvailableReactions()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-chat-available-reactions.md), [`messages.setDefaultReaction()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-default-reaction.md), [`messages.updateSavedReactionTag()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/update-saved-reaction-tag.md), [`stories.sendReaction()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/send-reaction.md), [`stories.sendStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/send-story.md)

## Python error class

```python
from miniproto.errors import ReactionInvalid
```

Public access: `miniproto.errors.ReactionInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
