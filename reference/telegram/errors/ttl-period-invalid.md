# TTL_PERIOD_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/ttl-period-invalid/

The specified TTL period is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.createChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/create-channel.md), [`messages.createChat()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/create-chat.md), [`messages.setDefaultHistoryTTL()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-default-history-ttl.md), [`messages.setHistoryTTL()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-history-ttl.md)

## Python error class

```python
from miniproto.errors import TtlPeriodInvalid
```

Public access: `miniproto.errors.TtlPeriodInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
