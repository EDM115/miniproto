---
title: "REQUEST_MSG_EXPIRED"
description: "The request specified in request_msg_id has already expired."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:REQUEST_MSG_EXPIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The request specified in request_msg_id has already expired.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.toggleNoForwards()`](/reference/telegram/functions/messages/toggle-no-forwards/)

## Python error class

```python
from miniproto.errors import RequestMsgExpired
```

Public access: `miniproto.errors.RequestMsgExpired`.

[Schema sources](/reference/telegram/#provenance)
