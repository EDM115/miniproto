# BROADCAST_PUBLIC_VOTERS_FORBIDDEN

Source: https://edm115.github.io/miniproto/reference/telegram/errors/broadcast-public-voters-forbidden/

You can't forward polls with public voters.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/forward-messages.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md)

## Python error class

```python
from miniproto.errors import BroadcastPublicVotersForbidden
```

Public access: `miniproto.errors.BroadcastPublicVotersForbidden`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
