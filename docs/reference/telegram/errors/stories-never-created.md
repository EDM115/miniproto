---
title: "STORIES_NEVER_CREATED"
description: "This peer hasn't ever posted any stories."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STORIES_NEVER_CREATED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

This peer hasn't ever posted any stories.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`stats.getStoryStats()`](/reference/telegram/functions/stats/get-story-stats/), [`stories.getStoriesByID()`](/reference/telegram/functions/stories/get-stories-by-id/), [`stories.readStories()`](/reference/telegram/functions/stories/read-stories/), [`stories.sendReaction()`](/reference/telegram/functions/stories/send-reaction/)

## Python error class

```python
from miniproto.errors import StoriesNeverCreated
```

Public access: `miniproto.errors.StoriesNeverCreated`.

[Schema sources](/reference/telegram/#provenance)
