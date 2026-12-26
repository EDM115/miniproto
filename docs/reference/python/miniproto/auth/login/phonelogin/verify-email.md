---
title: "miniproto.auth.login.PhoneLogin.verify_email"
description: "Verify the login email, then continue with the new stage returned by Telegram."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.auth.login.PhoneLogin.verify_email"
source_path: "src/miniproto/auth/login.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/auth/login.py#L198"
aliases: ["miniproto.PhoneLogin.verify_email","miniproto.auth.PhoneLogin.verify_email"]
module: "miniproto.auth.login"
---

## `miniproto.auth.login.PhoneLogin.verify_email()`

```python
verify_email(verification: str | types.EmailVerificationApple | types.EmailVerificationGoogle) -> types.AuthAuthorization | None
```

Verify the login email, then continue with the new stage returned by Telegram.

**Parameters:**

- **verification** (<code>str | EmailVerificationApple | EmailVerificationGoogle</code>) – Code sent to the setup email or an allowed Apple or Google verification token.
