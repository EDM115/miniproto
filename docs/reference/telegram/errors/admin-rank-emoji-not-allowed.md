---
title: "ADMIN_RANK_EMOJI_NOT_ALLOWED"
description: "An admin rank cannot contain emojis."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:ADMIN_RANK_EMOJI_NOT_ALLOWED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

An admin rank cannot contain emojis.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editAdmin()`](/reference/telegram/functions/channels/edit-admin/)

## Python error class

```python
from miniproto.errors import AdminRankEmojiNotAllowed
```

Public access: `miniproto.errors.AdminRankEmojiNotAllowed`.

[Schema sources](/reference/telegram/#provenance)
