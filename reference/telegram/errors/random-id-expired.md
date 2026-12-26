# RANDOM_ID_EXPIRED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/random-id-expired/

The specified `random_id` was expired (most likely it didn't follow the required `uint64_t random_id = (time() << 32) | ((uint64_t)random_uint32_t())` format, or the specified time is too far in the past).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendPaidReaction()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-paid-reaction.md)

## Python error class

```python
from miniproto.errors import RandomIdExpired
```

Public access: `miniproto.errors.RandomIdExpired`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
