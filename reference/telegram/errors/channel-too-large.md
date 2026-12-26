# CHANNEL_TOO_LARGE

Source: https://edm115.github.io/miniproto/reference/telegram/errors/channel-too-large/

Channel is too large to be deleted; this error is issued when trying to delete channels with more than 1000 members (subject to change).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.deleteChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/delete-channel.md)

## Python error class

```python
from miniproto.errors import ChannelTooLarge
```

Public access: `miniproto.errors.ChannelTooLarge`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
