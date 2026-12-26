# STORIES_TOO_MUCH

Source: https://edm115.github.io/miniproto/reference/telegram/errors/stories-too-much/

You have hit the maximum active stories limit as specified by the [`story_expiring_limit_*` client configuration parameters](https://core.telegram.org/api/config#story-expiring-limit-default): you should buy a [Premium](https://core.telegram.org/api/premium) subscription, delete an active story, or wait for the oldest story to expire.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`stories.canSendStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/can-send-story.md), [`stories.sendStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/send-story.md)

## Python error class

```python
from miniproto.errors import StoriesTooMuch
```

Public access: `miniproto.errors.StoriesTooMuch`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
