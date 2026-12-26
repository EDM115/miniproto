---
title: "STORIES_TOO_MUCH"
description: "You have hit the maximum active stories limit as specified by the [`story_expiring_limit_*` client configuration parameters](https://core.telegram.org/api/config#story-expiring-limit-default): you should buy a [Premium](https://core.telegram.org/api/premium) subscription, delete an active story, or wait for the oldest story to expire."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STORIES_TOO_MUCH"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You have hit the maximum active stories limit as specified by the [`story_expiring_limit_*` client configuration parameters](https://core.telegram.org/api/config#story-expiring-limit-default): you should buy a [Premium](https://core.telegram.org/api/premium) subscription, delete an active story, or wait for the oldest story to expire.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`stories.canSendStory()`](/reference/telegram/functions/stories/can-send-story/), [`stories.sendStory()`](/reference/telegram/functions/stories/send-story/)

## Python error class

```python
from miniproto.errors import StoriesTooMuch
```

Public access: `miniproto.errors.StoriesTooMuch`.

[Schema sources](/reference/telegram/#provenance)
