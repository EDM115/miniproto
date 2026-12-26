# CHANNEL_TOO_LARGE

Source: https://edm115.github.io/miniproto/reference/telegram/errors/channel-too-large-406/

Channel is too large to be deleted; this error is issued when trying to delete channels with more than 1000 members (subject to change).

## Error details

- code: 406
- parameterized: no
- mapped methods: [`channels.deleteChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/delete-channel.md)

## Python error class

```python
from miniproto.errors import ChannelTooLarge406
```

Public access: `miniproto.errors.ChannelTooLarge406`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
