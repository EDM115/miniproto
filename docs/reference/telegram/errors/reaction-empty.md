---
title: "REACTION_EMPTY"
description: "Empty reaction provided."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:REACTION_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Empty reaction provided.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendReaction()`](/reference/telegram/functions/messages/send-reaction/), [`messages.togglePaidReactionPrivacy()`](/reference/telegram/functions/messages/toggle-paid-reaction-privacy/)

## Python error class

```python
from miniproto.errors import ReactionEmpty
```

Public access: `miniproto.errors.ReactionEmpty`.

[Schema sources](/reference/telegram/#provenance)
