# PINNED_DIALOGS_TOO_MUCH

Source: https://edm115.github.io/miniproto/reference/telegram/errors/pinned-dialogs-too-much/

Too many pinned dialogs.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.getDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-dialogs.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`messages.toggleDialogPin()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/toggle-dialog-pin.md), [`updates.getChannelDifference()`](https://edm115.github.io/miniproto/reference/telegram/functions/updates/get-channel-difference.md)

## Python error class

```python
from miniproto.errors import PinnedDialogsTooMuch
```

Public access: `miniproto.errors.PinnedDialogsTooMuch`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
