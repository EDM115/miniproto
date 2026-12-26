---
title: "STORY_LIVE_ALREADY_%d"
description: "This peer already has an active live story, and its ID is equal to %d."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STORY_LIVE_ALREADY_%d"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

This peer already has an active live story, and its ID is equal to %d.

## Error details

- code: 400
- parameterized: yes
- mapped methods: [`stories.startLive()`](/reference/telegram/functions/stories/start-live/)

## Python error class

```python
from miniproto.errors import StoryLiveAlready
```

Public access: `miniproto.errors.StoryLiveAlready`.

[Schema sources](/reference/telegram/#provenance)
