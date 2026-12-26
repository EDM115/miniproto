---
title: "FROZEN_METHOD_INVALID"
description: "The current account is [frozen](https://core.telegram.org/api/auth#frozen-accounts), and thus cannot execute the specified action."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "420:FROZEN_METHOD_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The current account is [frozen](https://core.telegram.org/api/auth#frozen-accounts), and thus cannot execute the specified action.

## Error details

- code: 420
- parameterized: no
- mapped methods: [`channels.deleteMessages()`](/reference/telegram/functions/channels/delete-messages/), [`channels.joinChannel()`](/reference/telegram/functions/channels/join-channel/), [`channels.searchPosts()`](/reference/telegram/functions/channels/search-posts/)

## Python error class

```python
from miniproto.errors import FrozenMethodInvalid
```

Public access: `miniproto.errors.FrozenMethodInvalid`.

[Schema sources](/reference/telegram/#provenance)
