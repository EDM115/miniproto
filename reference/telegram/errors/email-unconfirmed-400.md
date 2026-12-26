# EMAIL_UNCONFIRMED_%d

Source: https://edm115.github.io/miniproto/reference/telegram/errors/email-unconfirmed-400/

The provided email isn't confirmed, %d is the length of the verification code that was just sent to the email: use [account.verifyEmail](https://core.telegram.org/method/account.verifyEmail) to enter the received verification code and enable the recovery email.

## Error details

- code: 400
- parameterized: yes
- mapped methods: [`account.updatePasswordSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-password-settings.md)

## Python error class

```python
from miniproto.errors import EmailUnconfirmedValue
```

Public access: `miniproto.errors.EmailUnconfirmedValue`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
