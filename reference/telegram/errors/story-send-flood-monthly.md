# STORY_SEND_FLOOD_MONTHLY_%d

Source: https://edm115.github.io/miniproto/reference/telegram/errors/story-send-flood-monthly/

You've hit the monthly story limit as specified by the [`stories_sent_monthly_limit_*` client configuration parameters](https://core.telegram.org/api/config#stories-sent-monthly-limit-default): wait %d seconds before posting a new story.

## Error details

- code: 400
- parameterized: yes
- mapped methods: [`stories.canSendStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/can-send-story.md)

## Python error class

```python
from miniproto.errors import StorySendFloodMonthly
```

Public access: `miniproto.errors.StorySendFloodMonthly`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
