# STORY_ID_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/story-id-invalid/

The specified story ID is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`messages.sendScreenshotNotification()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-screenshot-notification.md), [`stories.getStoryViewsList()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/get-story-views-list.md), [`stories.sendReaction()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/send-reaction.md), [`stories.togglePinnedToTop()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/toggle-pinned-to-top.md)

## Python error class

```python
from miniproto.errors import StoryIdInvalid
```

Public access: `miniproto.errors.StoryIdInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
