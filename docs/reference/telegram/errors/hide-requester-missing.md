---
title: "HIDE_REQUESTER_MISSING"
description: "The join request was missing or was already handled."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:HIDE_REQUESTER_MISSING"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The join request was missing or was already handled.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.hideAllChatJoinRequests()`](/reference/telegram/functions/messages/hide-all-chat-join-requests/), [`messages.hideChatJoinRequest()`](/reference/telegram/functions/messages/hide-chat-join-request/)

## Python error class

```python
from miniproto.errors import HideRequesterMissing
```

Public access: `miniproto.errors.HideRequesterMissing`.

[Schema sources](/reference/telegram/#provenance)
