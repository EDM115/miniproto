---
title: "SEARCH_WITH_LINK_NOT_SUPPORTED"
description: "You cannot provide a search query and an invite link at the same time."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:SEARCH_WITH_LINK_NOT_SUPPORTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You cannot provide a search query and an invite link at the same time.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.getChatInviteImporters()`](/reference/telegram/functions/messages/get-chat-invite-importers/)

## Python error class

```python
from miniproto.errors import SearchWithLinkNotSupported
```

Public access: `miniproto.errors.SearchWithLinkNotSupported`.

[Schema sources](/reference/telegram/#provenance)
