---
title: "QUIZ_ANSWER_MISSING"
description: "You can forward a quiz while hiding the original author only after choosing an option in the quiz."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:QUIZ_ANSWER_MISSING"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can forward a quiz while hiding the original author only after choosing an option in the quiz.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/)

## Python error class

```python
from miniproto.errors import QuizAnswerMissing
```

Public access: `miniproto.errors.QuizAnswerMissing`.

[Schema sources](/reference/telegram/#provenance)
