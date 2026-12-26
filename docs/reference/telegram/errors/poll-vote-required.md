---
title: "POLL_VOTE_REQUIRED"
description: "Cast a vote in the poll before calling this method."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:POLL_VOTE_REQUIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Cast a vote in the poll before calling this method.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.getPollVotes()`](/reference/telegram/functions/messages/get-poll-votes/)

## Python error class

```python
from miniproto.errors import PollVoteRequired
```

Public access: `miniproto.errors.PollVoteRequired`.

[Schema sources](/reference/telegram/#provenance)
