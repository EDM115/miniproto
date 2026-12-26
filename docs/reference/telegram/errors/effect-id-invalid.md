---
title: "EFFECT_ID_INVALID"
description: "The specified effect ID is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:EFFECT_ID_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified effect ID is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMultiMedia()`](/reference/telegram/functions/messages/send-multi-media/)

## Python error class

```python
from miniproto.errors import EffectIdInvalid
```

Public access: `miniproto.errors.EffectIdInvalid`.

[Schema sources](/reference/telegram/#provenance)
