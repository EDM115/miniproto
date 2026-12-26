# AI_COMPOSE_TASK_MISSING

Source: https://edm115.github.io/miniproto/reference/telegram/errors/ai-compose-task-missing/

No AI task was specified. The caller must provide at least one of: proofread, translate (with a target language), tone, or emojify.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.composeMessageWithAI()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/compose-message-with-ai.md)

## Python error class

```python
from miniproto.errors import AiComposeTaskMissing
```

Public access: `miniproto.errors.AiComposeTaskMissing`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
