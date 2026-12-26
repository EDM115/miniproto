# miniproto.auth.login.PhoneLogin.verify_email()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/login/phonelogin/verify-email/

## `miniproto.auth.login.PhoneLogin.verify_email()`

```python
verify_email(verification: str | types.EmailVerificationApple | types.EmailVerificationGoogle) -> types.AuthAuthorization | None
```

Verify the login email, then continue with the new stage returned by Telegram.

**Parameters:**

- **verification** (<code>str | EmailVerificationApple | EmailVerificationGoogle</code>) – Code sent to the setup email or an allowed Apple or Google verification token.
