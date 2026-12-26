---
title: "AICOMPOSE_TONE_INVALID"
description: "The specified tone is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:AICOMPOSE_TONE_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified tone is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`aicompose.deleteTone()`](/reference/telegram/functions/aicompose/delete-tone/), [`aicompose.getTone()`](/reference/telegram/functions/aicompose/get-tone/), [`aicompose.getToneExample()`](/reference/telegram/functions/aicompose/get-tone-example/), [`aicompose.saveTone()`](/reference/telegram/functions/aicompose/save-tone/), [`aicompose.updateTone()`](/reference/telegram/functions/aicompose/update-tone/)

## Python error class

```python
from miniproto.errors import AicomposeToneInvalid
```

Public access: `miniproto.errors.AicomposeToneInvalid`.

[Schema sources](/reference/telegram/#provenance)
