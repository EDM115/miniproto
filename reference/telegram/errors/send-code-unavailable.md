# SEND_CODE_UNAVAILABLE

Source: https://edm115.github.io/miniproto/reference/telegram/errors/send-code-unavailable/

Returned when all available options for this type of number were already used (e.g. flash-call, then SMS, then this error might be returned to trigger a second resend).

## Error details

- code: 406
- parameterized: no
- mapped methods: [`auth.resendCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/resend-code.md)

## Python error class

```python
from miniproto.errors import SendCodeUnavailable
```

Public access: `miniproto.errors.SendCodeUnavailable`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
