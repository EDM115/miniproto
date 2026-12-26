---
title: "STORY_ID_INVALID"
description: "The specified story ID is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STORY_ID_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified story ID is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.sendScreenshotNotification()`](/reference/telegram/functions/messages/send-screenshot-notification/), [`stories.getStoryViewsList()`](/reference/telegram/functions/stories/get-story-views-list/), [`stories.sendReaction()`](/reference/telegram/functions/stories/send-reaction/), [`stories.togglePinnedToTop()`](/reference/telegram/functions/stories/toggle-pinned-to-top/)

## Python error class

```python
from miniproto.errors import StoryIdInvalid
```

Public access: `miniproto.errors.StoryIdInvalid`.

[Schema sources](/reference/telegram/#provenance)
