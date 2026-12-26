# BOT_FORUM_CREATE_FORBIDDEN

Source: https://edm115.github.io/miniproto/reference/telegram/errors/bot-forum-create-forbidden/

Since the bot's user.bot_forum_can_manage_topics flag is **not** set, the user cannot create or modify bot forum topics.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.createForumTopic()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/create-forum-topic.md)

## Python error class

```python
from miniproto.errors import BotForumCreateForbidden
```

Public access: `miniproto.errors.BotForumCreateForbidden`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
