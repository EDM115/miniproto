# FROZEN_PARTICIPANT_MISSING

Source: https://edm115.github.io/miniproto/reference/telegram/errors/frozen-participant-missing/

The current account is [frozen](https://core.telegram.org/api/auth#frozen-accounts), and cannot access the specified peer.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.getMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-messages.md), [`messages.getHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-history.md), [`messages.getPeerDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-peer-dialogs.md), [`updates.getChannelDifference()`](https://edm115.github.io/miniproto/reference/telegram/functions/updates/get-channel-difference.md)

## Python error class

```python
from miniproto.errors import FrozenParticipantMissing
```

Public access: `miniproto.errors.FrozenParticipantMissing`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
