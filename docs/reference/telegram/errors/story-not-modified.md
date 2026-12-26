---
title: "STORY_NOT_MODIFIED"
description: "The new story information you passed is equal to the previous story information, thus it wasn't modified."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STORY_NOT_MODIFIED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The new story information you passed is equal to the previous story information, thus it wasn't modified.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`stories.editStory()`](/reference/telegram/functions/stories/edit-story/)

## Python error class

```python
from miniproto.errors import StoryNotModified
```

Public access: `miniproto.errors.StoryNotModified`.

[Schema sources](/reference/telegram/#provenance)
