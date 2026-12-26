---
title: "USER_PUBLIC_MISSING"
description: "Cannot generate a link to stories posted by a peer without a username."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:USER_PUBLIC_MISSING"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Cannot generate a link to stories posted by a peer without a username.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`stories.exportStoryLink()`](/reference/telegram/functions/stories/export-story-link/)

## Python error class

```python
from miniproto.errors import UserPublicMissing
```

Public access: `miniproto.errors.UserPublicMissing`.

[Schema sources](/reference/telegram/#provenance)
