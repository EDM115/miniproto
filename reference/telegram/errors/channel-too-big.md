# CHANNEL_TOO_BIG

Source: https://edm115.github.io/miniproto/reference/telegram/errors/channel-too-big/

This channel has too many participants (>1000) to be deleted.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.deleteHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/delete-history.md)

## Python error class

```python
from miniproto.errors import ChannelTooBig
```

Public access: `miniproto.errors.ChannelTooBig`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
