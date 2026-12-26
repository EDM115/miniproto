# PHONE_NUMBER_BANNED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/phone-number-banned/

The provided phone number is banned from telegram.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.sendChangePhoneCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/send-change-phone-code.md), `auth.checkPhone` (unavailable in this API snapshot), [`auth.sendCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/send-code.md)

## Python error class

```python
from miniproto.errors import PhoneNumberBanned
```

Public access: `miniproto.errors.PhoneNumberBanned`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
