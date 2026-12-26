---
title: "FORUM_ENABLED"
description: "You can't execute the specified action because the group is a [forum](https://core.telegram.org/api/forum), disable forum functionality to continue."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:FORUM_ENABLED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't execute the specified action because the group is a [forum](https://core.telegram.org/api/forum), disable forum functionality to continue.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.convertToGigagroup()`](/reference/telegram/functions/channels/convert-to-gigagroup/), [`channels.togglePreHistoryHidden()`](/reference/telegram/functions/channels/toggle-pre-history-hidden/)

## Python error class

```python
from miniproto.errors import ForumEnabled
```

Public access: `miniproto.errors.ForumEnabled`.

[Schema sources](/reference/telegram/#provenance)
