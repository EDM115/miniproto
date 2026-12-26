# STORY_SEND_FLOOD_WEEKLY_%d

Source: https://edm115.github.io/miniproto/reference/telegram/errors/story-send-flood-weekly/

You've hit the weekly story limit as specified by the [`stories_sent_weekly_limit_*` client configuration parameters](https://core.telegram.org/api/config#stories-sent-weekly-limit-default): wait for %d seconds before posting a new story.

## Error details

- code: 400
- parameterized: yes
- mapped methods: [`stories.canSendStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/can-send-story.md)

## Python error class

```python
from miniproto.errors import StorySendFloodWeekly
```

Public access: `miniproto.errors.StorySendFloodWeekly`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
