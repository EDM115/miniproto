---
title: "REACTION_INVALID"
description: "The specified reaction is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:REACTION_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified reaction is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendReaction()`](/reference/telegram/functions/messages/send-reaction/), [`messages.setChatAvailableReactions()`](/reference/telegram/functions/messages/set-chat-available-reactions/), [`messages.setDefaultReaction()`](/reference/telegram/functions/messages/set-default-reaction/), [`messages.updateSavedReactionTag()`](/reference/telegram/functions/messages/update-saved-reaction-tag/), [`stories.sendReaction()`](/reference/telegram/functions/stories/send-reaction/), [`stories.sendStory()`](/reference/telegram/functions/stories/send-story/)

## Python error class

```python
from miniproto.errors import ReactionInvalid
```

Public access: `miniproto.errors.ReactionInvalid`.

[Schema sources](/reference/telegram/#provenance)
