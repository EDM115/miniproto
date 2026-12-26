---
title: "QUIZ_MULTIPLE_INVALID"
description: "Quizzes can't have the multiple_choice flag set!"
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:QUIZ_MULTIPLE_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Quizzes can't have the multiple_choice flag set!

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/)

## Python error class

```python
from miniproto.errors import QuizMultipleInvalid
```

Public access: `miniproto.errors.QuizMultipleInvalid`.

[Schema sources](/reference/telegram/#provenance)
