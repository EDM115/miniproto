---
title: "SLOWMODE_MULTI_MSGS_DISABLED"
description: "Slowmode is enabled, you cannot forward multiple messages to this group."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:SLOWMODE_MULTI_MSGS_DISABLED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Slowmode is enabled, you cannot forward multiple messages to this group.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/)

## Python error class

```python
from miniproto.errors import SlowmodeMultiMsgsDisabled
```

Public access: `miniproto.errors.SlowmodeMultiMsgsDisabled`.

[Schema sources](/reference/telegram/#provenance)
