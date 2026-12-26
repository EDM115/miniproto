---
title: "BUTTON_POS_INVALID"
description: "The position of one of the keyboard buttons is invalid (i.e. a Game or Pay button not in the first position, and so on...)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BUTTON_POS_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The position of one of the keyboard buttons is invalid (i.e. a Game or Pay button not in the first position, and so on...).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/)

## Python error class

```python
from miniproto.errors import ButtonPosInvalid
```

Public access: `miniproto.errors.ButtonPosInvalid`.

[Schema sources](/reference/telegram/#provenance)
