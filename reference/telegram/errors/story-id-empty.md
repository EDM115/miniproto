# STORY_ID_EMPTY

Source: https://edm115.github.io/miniproto/reference/telegram/errors/story-id-empty/

You specified no story IDs.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`stories.deleteStories()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/delete-stories.md), [`stories.exportStoryLink()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/export-story-link.md), [`stories.getStoriesByID()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/get-stories-by-id.md), [`stories.getStoriesViews()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/get-stories-views.md), [`stories.incrementStoryViews()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/increment-story-views.md), [`stories.sendReaction()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/send-reaction.md)

## Python error class

```python
from miniproto.errors import StoryIdEmpty
```

Public access: `miniproto.errors.StoryIdEmpty`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
