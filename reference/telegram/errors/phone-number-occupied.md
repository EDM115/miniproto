# PHONE_NUMBER_OCCUPIED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/phone-number-occupied/

The phone number is already in use.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.changePhone()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/change-phone.md), [`account.sendChangePhoneCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/send-change-phone-code.md), [`auth.signUp()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/sign-up.md)

## Python error class

```python
from miniproto.errors import PhoneNumberOccupied
```

Public access: `miniproto.errors.PhoneNumberOccupied`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
