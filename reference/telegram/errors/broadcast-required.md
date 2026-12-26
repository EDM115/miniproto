# BROADCAST_REQUIRED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/broadcast-required/

This method can only be called on a channel, please use stats.getMegagroupStats for supergroups.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`stats.getBroadcastStats()`](https://edm115.github.io/miniproto/reference/telegram/functions/stats/get-broadcast-stats.md)

## Python error class

```python
from miniproto.errors import BroadcastRequired
```

Public access: `miniproto.errors.BroadcastRequired`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
