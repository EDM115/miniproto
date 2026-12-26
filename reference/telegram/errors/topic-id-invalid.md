# TOPIC_ID_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/topic-id-invalid/

The specified topic ID is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: `channels.deleteTopicHistory` (unavailable in this API snapshot), `channels.editForumTopic` (unavailable in this API snapshot), `channels.updatePinnedForumTopic` (unavailable in this API snapshot), [`messages.getDiscussionMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-discussion-message.md), [`messages.getReplies()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-replies.md)

## Python error class

```python
from miniproto.errors import TopicIdInvalid
```

Public access: `miniproto.errors.TopicIdInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
