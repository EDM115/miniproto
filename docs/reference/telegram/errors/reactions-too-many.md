---
title: "REACTIONS_TOO_MANY"
description: "The message already has exactly `reactions_uniq_max` reaction emojis, you can't react with a new emoji, see [the docs for more info &raquo;](https://core.telegram.org/api/config#client-configuration)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:REACTIONS_TOO_MANY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The message already has exactly `reactions_uniq_max` reaction emojis, you can't react with a new emoji, see [the docs for more info &raquo;](https://core.telegram.org/api/config#client-configuration).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendReaction()`](/reference/telegram/functions/messages/send-reaction/)

## Python error class

```python
from miniproto.errors import ReactionsTooMany
```

Public access: `miniproto.errors.ReactionsTooMany`.

[Schema sources](/reference/telegram/#provenance)
