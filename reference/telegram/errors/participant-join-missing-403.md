# PARTICIPANT_JOIN_MISSING

Source: https://edm115.github.io/miniproto/reference/telegram/errors/participant-join-missing-403/

Trying to enable a presentation, when the user hasn't joined the Video Chat with [phone.joinGroupCall](https://core.telegram.org/method/phone.joinGroupCall).

## Error details

- code: 403
- parameterized: no
- mapped methods: [`phone.joinGroupCallPresentation()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/join-group-call-presentation.md)

## Python error class

```python
from miniproto.errors import ParticipantJoinMissing403
```

Public access: `miniproto.errors.ParticipantJoinMissing403`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
