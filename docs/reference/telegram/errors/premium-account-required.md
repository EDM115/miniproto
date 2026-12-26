---
title: "PREMIUM_ACCOUNT_REQUIRED"
description: "A premium account is required to execute this action."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PREMIUM_ACCOUNT_REQUIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

A premium account is required to execute this action.

## Error details

- code: 400
- parameterized: no
- mapped methods: `channels.reportSponsoredMessage` (unavailable in this API snapshot), [`stories.activateStealthMode()`](/reference/telegram/functions/stories/activate-stealth-mode/), `stories.applyBoost` (unavailable in this API snapshot), `stories.canApplyBoost` (unavailable in this API snapshot), [`stories.canSendStory()`](/reference/telegram/functions/stories/can-send-story/), [`stories.sendStory()`](/reference/telegram/functions/stories/send-story/)

## Python error class

```python
from miniproto.errors import PremiumAccountRequired
```

Public access: `miniproto.errors.PremiumAccountRequired`.

[Schema sources](/reference/telegram/#provenance)
