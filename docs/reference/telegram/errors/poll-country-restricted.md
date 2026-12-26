---
title: "POLL_COUNTRY_RESTRICTED"
description: "Users from the current user's country cannot vote in this [country-restricted poll &raquo;](https://core.telegram.org/api/poll#country-restricted-polls)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:POLL_COUNTRY_RESTRICTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Users from the current user's country cannot vote in this [country-restricted poll &raquo;](https://core.telegram.org/api/poll#country-restricted-polls).

## Error details

- code: 406
- parameterized: no
- mapped methods: [`messages.sendVote()`](/reference/telegram/functions/messages/send-vote/)

## Python error class

```python
from miniproto.errors import PollCountryRestricted
```

Public access: `miniproto.errors.PollCountryRestricted`.

[Schema sources](/reference/telegram/#provenance)
