---
title: "STORY_SEND_FLOOD_WEEKLY_%d"
description: "You've hit the weekly story limit as specified by the [`stories_sent_weekly_limit_*` client configuration parameters](https://core.telegram.org/api/config#stories-sent-weekly-limit-default): wait for %d seconds before posting a new story."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STORY_SEND_FLOOD_WEEKLY_%d"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You've hit the weekly story limit as specified by the [`stories_sent_weekly_limit_*` client configuration parameters](https://core.telegram.org/api/config#stories-sent-weekly-limit-default): wait for %d seconds before posting a new story.

## Error details

- code: 400
- parameterized: yes
- mapped methods: [`stories.canSendStory()`](/reference/telegram/functions/stories/can-send-story/)

## Python error class

```python
from miniproto.errors import StorySendFloodWeekly
```

Public access: `miniproto.errors.StorySendFloodWeekly`.

[Schema sources](/reference/telegram/#provenance)
