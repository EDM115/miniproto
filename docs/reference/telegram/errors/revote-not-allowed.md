---
title: "REVOTE_NOT_ALLOWED"
description: "You cannot change your vote."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:REVOTE_NOT_ALLOWED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You cannot change your vote.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendVote()`](/reference/telegram/functions/messages/send-vote/)

## Python error class

```python
from miniproto.errors import RevoteNotAllowed
```

Public access: `miniproto.errors.RevoteNotAllowed`.

[Schema sources](/reference/telegram/#provenance)
