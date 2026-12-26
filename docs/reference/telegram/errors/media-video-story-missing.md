---
title: "MEDIA_VIDEO_STORY_MISSING"
description: "A non-story video cannot be repubblished as a story (emitted when trying to resend a non-story video as a story using inputDocument)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MEDIA_VIDEO_STORY_MISSING"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

A non-story video cannot be repubblished as a story (emitted when trying to resend a non-story video as a story using inputDocument).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`stories.sendStory()`](/reference/telegram/functions/stories/send-story/)

## Python error class

```python
from miniproto.errors import MediaVideoStoryMissing
```

Public access: `miniproto.errors.MediaVideoStoryMissing`.

[Schema sources](/reference/telegram/#provenance)
