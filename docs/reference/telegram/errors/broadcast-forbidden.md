---
title: "BROADCAST_FORBIDDEN"
description: "Channel poll voters and reactions cannot be fetched to prevent deanonymization."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:BROADCAST_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Channel poll voters and reactions cannot be fetched to prevent deanonymization.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.getMessageReactionsList()`](/reference/telegram/functions/messages/get-message-reactions-list/), [`messages.getPollVotes()`](/reference/telegram/functions/messages/get-poll-votes/)

## Python error class

```python
from miniproto.errors import BroadcastForbidden
```

Public access: `miniproto.errors.BroadcastForbidden`.

[Schema sources](/reference/telegram/#provenance)
