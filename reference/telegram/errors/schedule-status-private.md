# SCHEDULE_STATUS_PRIVATE

Source: https://edm115.github.io/miniproto/reference/telegram/errors/schedule-status-private/

Can't schedule until user is online, if the user's last seen timestamp is hidden by their privacy settings.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md)

## Python error class

```python
from miniproto.errors import ScheduleStatusPrivate
```

Public access: `miniproto.errors.ScheduleStatusPrivate`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
