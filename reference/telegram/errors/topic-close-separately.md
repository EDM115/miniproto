# TOPIC_CLOSE_SEPARATELY

Source: https://edm115.github.io/miniproto/reference/telegram/errors/topic-close-separately/

The `close` flag cannot be provided together with any of the other flags.

## Error details

- code: 400
- parameterized: no
- mapped methods: `channels.editForumTopic` (unavailable in this API snapshot), [`messages.editForumTopic()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-forum-topic.md)

## Python error class

```python
from miniproto.errors import TopicCloseSeparately
```

Public access: `miniproto.errors.TopicCloseSeparately`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
