---
title: "STORY_PERIOD_INVALID"
description: "The specified story period is invalid for this account."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STORY_PERIOD_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified story period is invalid for this account.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`stories.sendStory()`](/reference/telegram/functions/stories/send-story/)

## Python error class

```python
from miniproto.errors import StoryPeriodInvalid
```

Public access: `miniproto.errors.StoryPeriodInvalid`.

[Schema sources](/reference/telegram/#provenance)
