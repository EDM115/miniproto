---
title: "BOOSTS_REQUIRED"
description: "The specified channel must first be [boosted by its users](https://core.telegram.org/api/boost) in order to perform this action."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BOOSTS_REQUIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified channel must first be [boosted by its users](https://core.telegram.org/api/boost) in order to perform this action.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.updateColor()`](/reference/telegram/functions/channels/update-color/), [`stories.canSendStory()`](/reference/telegram/functions/stories/can-send-story/), [`stories.sendStory()`](/reference/telegram/functions/stories/send-story/)

## Python error class

```python
from miniproto.errors import BoostsRequired
```

Public access: `miniproto.errors.BoostsRequired`.

[Schema sources](/reference/telegram/#provenance)
