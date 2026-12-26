# FRESH_RESET_AUTHORISATION_FORBIDDEN

Source: https://edm115.github.io/miniproto/reference/telegram/errors/fresh-reset-authorisation-forbidden/

You can't logout other sessions if less than 24 hours have passed since you logged on the current session.

## Error details

- code: 406
- parameterized: no
- mapped methods: [`account.initPasskeyRegistration()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/init-passkey-registration.md), [`account.resetAuthorization()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/reset-authorization.md), [`account.setAuthorizationTTL()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/set-authorization-ttl.md), [`auth.resetAuthorizations()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/reset-authorizations.md)

## Python error class

```python
from miniproto.errors import FreshResetAuthorisationForbidden
```

Public access: `miniproto.errors.FreshResetAuthorisationForbidden`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
