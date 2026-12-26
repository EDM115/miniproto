---
title: "MEDIA_TYPE_INVALID"
description: "The specified media type cannot be used in stories."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MEDIA_TYPE_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified media type cannot be used in stories.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`stories.sendStory()`](/reference/telegram/functions/stories/send-story/)

## Python error class

```python
from miniproto.errors import MediaTypeInvalid
```

Public access: `miniproto.errors.MediaTypeInvalid`.

[Schema sources](/reference/telegram/#provenance)
