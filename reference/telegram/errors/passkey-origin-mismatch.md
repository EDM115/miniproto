# PASSKEY_ORIGIN_MISMATCH

Source: https://edm115.github.io/miniproto/reference/telegram/errors/passkey-origin-mismatch/

Third-party clients currently don't support passkeys even when changing the origin.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.registerPasskey()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/register-passkey.md), [`auth.finishPasskeyLogin()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/finish-passkey-login.md)

## Python error class

```python
from miniproto.errors import PasskeyOriginMismatch
```

Public access: `miniproto.errors.PasskeyOriginMismatch`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
