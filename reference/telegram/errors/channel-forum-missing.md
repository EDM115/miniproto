# CHANNEL_FORUM_MISSING

Source: https://edm115.github.io/miniproto/reference/telegram/errors/channel-forum-missing/

This supergroup is not a forum.

## Error details

- code: 400
- parameterized: no
- mapped methods: `channels.createForumTopic` (unavailable in this API snapshot), `channels.deleteTopicHistory` (unavailable in this API snapshot), `channels.editForumTopic` (unavailable in this API snapshot), `channels.getForumTopics` (unavailable in this API snapshot), `channels.getForumTopicsByID` (unavailable in this API snapshot), `channels.updatePinnedForumTopic` (unavailable in this API snapshot), [`messages.createForumTopic()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/create-forum-topic.md), [`messages.getForumTopics()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-forum-topics.md)

## Python error class

```python
from miniproto.errors import ChannelForumMissing
```

Public access: `miniproto.errors.ChannelForumMissing`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
