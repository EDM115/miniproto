# PARTICIPANT_JOIN_MISSING

Source: https://edm115.github.io/miniproto/reference/telegram/errors/participant-join-missing/

Trying to enable a presentation, when the user hasn't joined the Video Chat with [phone.joinGroupCall](https://core.telegram.org/method/phone.joinGroupCall).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`phone.editGroupCallParticipant()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/edit-group-call-participant.md), [`phone.joinGroupCallPresentation()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/join-group-call-presentation.md)

## Python error class

```python
from miniproto.errors import ParticipantJoinMissing
```

Public access: `miniproto.errors.ParticipantJoinMissing`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
