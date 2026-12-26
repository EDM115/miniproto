---
title: "PARENT_PEER_INVALID"
description: "The specified `parent_peer` is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PARENT_PEER_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified `parent_peer` is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.getPaidMessagesRevenue()`](/reference/telegram/functions/account/get-paid-messages-revenue/), [`account.toggleNoPaidMessagesException()`](/reference/telegram/functions/account/toggle-no-paid-messages-exception/), [`messages.getSavedHistory()`](/reference/telegram/functions/messages/get-saved-history/), [`messages.readSavedHistory()`](/reference/telegram/functions/messages/read-saved-history/)

## Python error class

```python
from miniproto.errors import ParentPeerInvalid
```

Public access: `miniproto.errors.ParentPeerInvalid`.

[Schema sources](/reference/telegram/#provenance)
