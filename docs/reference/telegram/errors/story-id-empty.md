---
title: "STORY_ID_EMPTY"
description: "You specified no story IDs."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STORY_ID_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You specified no story IDs.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`stories.deleteStories()`](/reference/telegram/functions/stories/delete-stories/), [`stories.exportStoryLink()`](/reference/telegram/functions/stories/export-story-link/), [`stories.getStoriesByID()`](/reference/telegram/functions/stories/get-stories-by-id/), [`stories.getStoriesViews()`](/reference/telegram/functions/stories/get-stories-views/), [`stories.incrementStoryViews()`](/reference/telegram/functions/stories/increment-story-views/), [`stories.sendReaction()`](/reference/telegram/functions/stories/send-reaction/)

## Python error class

```python
from miniproto.errors import StoryIdEmpty
```

Public access: `miniproto.errors.StoryIdEmpty`.

[Schema sources](/reference/telegram/#provenance)
