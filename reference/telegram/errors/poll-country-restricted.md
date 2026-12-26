# POLL_COUNTRY_RESTRICTED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/poll-country-restricted/

Users from the current user's country cannot vote in this [country-restricted poll &raquo;](https://core.telegram.org/api/poll#country-restricted-polls).

## Error details

- code: 406
- parameterized: no
- mapped methods: [`messages.sendVote()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-vote.md)

## Python error class

```python
from miniproto.errors import PollCountryRestricted
```

Public access: `miniproto.errors.PollCountryRestricted`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
