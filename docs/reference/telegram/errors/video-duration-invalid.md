---
title: "VIDEO_DURATION_INVALID"
description: "The duration of the specified video is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:VIDEO_DURATION_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The duration of the specified video is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`stories.sendStory()`](/reference/telegram/functions/stories/send-story/)

## Python error class

```python
from miniproto.errors import VideoDurationInvalid
```

Public access: `miniproto.errors.VideoDurationInvalid`.

[Schema sources](/reference/telegram/#provenance)
