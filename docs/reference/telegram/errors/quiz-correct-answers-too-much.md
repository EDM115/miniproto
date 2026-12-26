---
title: "QUIZ_CORRECT_ANSWERS_TOO_MUCH"
description: "You specified too many correct answers in a quiz, quizzes can only have one right answer!"
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:QUIZ_CORRECT_ANSWERS_TOO_MUCH"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You specified too many correct answers in a quiz, quizzes can only have one right answer!

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/)

## Python error class

```python
from miniproto.errors import QuizCorrectAnswersTooMuch
```

Public access: `miniproto.errors.QuizCorrectAnswersTooMuch`.

[Schema sources](/reference/telegram/#provenance)
