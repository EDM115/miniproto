---
title: "POLL_MEMBER_RESTRICTED"
description: "Only channel subscribers can vote in this poll."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:POLL_MEMBER_RESTRICTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Only channel subscribers can vote in this poll.

## Error details

- code: 406
- parameterized: no
- mapped methods: [`messages.sendVote()`](/reference/telegram/functions/messages/send-vote/)

## Python error class

```python
from miniproto.errors import PollMemberRestricted
```

Public access: `miniproto.errors.PollMemberRestricted`.

[Schema sources](/reference/telegram/#provenance)
